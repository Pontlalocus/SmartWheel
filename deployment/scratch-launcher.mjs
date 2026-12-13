import {createServer} from 'node:http';
import {execFile, spawn} from 'node:child_process';
import {promisify} from 'node:util';
import {randomUUID} from 'node:crypto';
import {mkdir, writeFile, access} from 'node:fs/promises';
import {join} from 'node:path';
import {homedir} from 'node:os';

const editorOrigins = new Set(['http://127.0.0.1:8601', 'http://localhost:8601']);
const outputRoot = join(homedir(), 'SmartWheel', 'Scratch');
const idePath = join(process.env.ProgramFiles || 'C:\\Program Files', 'Arduino IDE', 'Arduino IDE.exe');
const cliPath = join(idePath, '..', 'resources', 'app', 'lib', 'backend', 'resources', 'arduino-cli.exe');
const explorerPath = join(process.env.SystemRoot || 'C:\\Windows', 'explorer.exe');
let busy = false;
let scan;
const run = promisify(execFile);

async function detectBoards () {
    const {stdout} = await run(cliPath, ['board', 'list', '--format', 'json'], {
        timeout: 5000, windowsHide: true, maxBuffer: 128 * 1024
    });
    return (JSON.parse(stdout).detected_ports || []).filter(({port}) =>
        port.protocol === 'serial' && /^COM\d+$/i.test(port.address)
    ).map(({port, matching_boards: boards = []}) => {
        const nano = boards.find(({fqbn}) => fqbn === 'arduino:avr:nano');
        const vid = String(port.properties?.vid || '').toLowerCase();
        const pid = String(port.properties?.pid || '').toLowerCase();
        const adapter = vid === '0x1a86' && ['0x7523', '0x5523'].includes(pid) ? 'CH340/CH341' :
            vid === '0x0403' && pid === '0x6001' ? 'FTDI FT232' : '';
        return {
            port: port.address,
            connector: port.protocol_label || 'Serial',
            name: nano?.name || boards[0]?.name || (adapter ? `${adapter} adapter` : 'Serial device'),
            kind: nano ? 'nano' : adapter && !boards.length ? 'candidate' : 'other'
        };
    });
}

function launch (path, args) {
    return new Promise((resolve, reject) => {
        const child = spawn(path, args, {detached: true, stdio: 'ignore'});
        child.once('error', reject);
        child.once('spawn', () => {
            child.unref();
            resolve();
        });
    });
}

createServer(async (request, response) => {
    const send = (status, message) => {
        response.writeHead(status, {'Content-Type': 'application/json'});
        response.end(JSON.stringify({message}));
    };
    const origin = request.headers.origin;
    if (!editorOrigins.has(origin) || !['/open', '/boards'].includes(request.url)) {
        return send(403, 'Editor origin not allowed.');
    }
    response.setHeader('Access-Control-Allow-Origin', origin);
    response.setHeader('Vary', 'Origin');
    if (request.url === '/boards') {
        if (request.method !== 'GET') return send(405, 'Use GET to detect boards.');
        try {
            scan ??= detectBoards().finally(() => { scan = undefined; });
            const boards = await scan;
            response.setHeader('Cache-Control', 'no-store');
            response.writeHead(200, {'Content-Type': 'application/json'});
            return response.end(JSON.stringify({boards}));
        } catch {
            return send(503, 'Arduino CLI could not scan ports. Check that Arduino IDE is installed.');
        }
    }
    if (request.method === 'OPTIONS') {
        response.writeHead(204, {
            'Access-Control-Allow-Methods': 'POST',
            'Access-Control-Allow-Headers': 'Content-Type'
        });
        return response.end();
    }
    if (request.method !== 'POST' || request.headers['content-type'] !== 'application/json') {
        return send(415, 'Expected a Scratch JSON request.');
    }
    if (busy) return send(409, 'A sketch is already opening.');
    busy = true;
    try {
        let body = '';
        for await (const chunk of request) {
            body += chunk.toString();
            if (body.length > 8192) return send(413, 'Sketch is too large.');
        }
        const {destination, sketch, port, processor = 'atmega328old'} = JSON.parse(body);
        if (!['ide', 'folder'].includes(destination) || typeof sketch !== 'string' ||
            !sketch.startsWith('// SmartWheel Nano deployment demo\n')) {
            return send(400, 'Expected a SmartWheel demo sketch.');
        }
        const executable = destination === 'ide' ? idePath : explorerPath;
        await access(executable);
        let selectedPort;
        if (destination === 'ide') {
            if (!['atmega328', 'atmega328old'].includes(processor)) return send(400, 'Select a Nano processor.');
            const candidates = (await detectBoards()).filter(board => board.kind !== 'other');
            selectedPort = port ? candidates.find(board => board.port === port) :
                (candidates.length === 1 ? candidates[0] : undefined);
            if ((port || candidates.length > 1) && !selectedPort) {
                return send(409, 'Select a connected Nano port in the Arduino connection panel.');
            }
        }
        const folder = join(outputRoot, randomUUID(), 'SmartWheelDemo');
        const sketchPath = join(folder, 'SmartWheelDemo.ino');
        await mkdir(folder, {recursive: true});
        await writeFile(sketchPath, sketch);
        if (selectedPort) {
            await run(cliPath, ['board', 'attach', '--fqbn', `arduino:avr:nano:cpu=${processor}`,
                '--port', selectedPort.port, folder], {timeout: 10000, windowsHide: true});
        }
        await launch(executable, [destination === 'ide' ? sketchPath : folder]);
        send(200, selectedPort ? `Opened Arduino Nano sketch on ${selectedPort.port}.` :
            (destination === 'ide' ? 'Sketch opened in Arduino IDE. Connect your Nano to select a port.' :
                'Sketch folder opened.'));
    } catch (error) {
        const message = error.code === 'ENOENT' ? 'Arduino IDE or File Explorer could not be found.' : 'Could not save or open the sketch.';
        send(400, message);
    } finally {
        busy = false;
    }
}).listen(8602, '127.0.0.1', () => console.log('SmartWheel launcher listening on 127.0.0.1:8602'));
