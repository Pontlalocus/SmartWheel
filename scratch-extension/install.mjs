import {execFileSync} from 'node:child_process';
import {mkdirSync, readFileSync, writeFileSync, copyFileSync} from 'node:fs';
import {resolve, join} from 'node:path';
import {installBoardStatus} from './install-board-status.mjs';

const commit = '4b58123a16654221839f67e021269c8460604c79';
if (process.argv.length !== 3) throw new Error('Usage: node install.mjs <scratch-editor checkout>');
const root = resolve(process.argv[2]);
const git = (...args) => execFileSync('git', ['-C', root, ...args], {encoding: 'utf8'}).trim();
if (git('rev-parse', 'HEAD') !== commit || git('status', '--porcelain')) {
    throw new Error(`Use a clean Scratch checkout at ${commit}.`);
}

const manager = join(root, 'packages/scratch-vm/src/extension-support/extension-manager.js');
const library = join(root, 'packages/scratch-gui/src/lib/libraries/extensions/index.jsx');
const guiPackage = join(root, 'packages/scratch-gui/package.json');
function insert(file, anchor, addition) {
    const source = readFileSync(file, 'utf8');
    if (source.split(anchor).length !== 2) throw new Error(`Missing or ambiguous anchor in ${file}`);
    return source.replace(anchor, anchor + addition);
}

const managerSource = insert(manager, 'const builtinExtensions = {',
    "\n    smartwheel: () => require('../extensions/scratch3_smartwheel'),");
const librarySource = insert(library, 'export default [', `
    {
        name: 'SmartWheel Arduino',
        extensionId: 'smartwheel',
        iconURL: penIconURL,
        insetIconURL: penInsetIconURL,
        description: 'Build and download an Arduino Nano LED program.'
    },`);
const extension = join(root, 'packages/scratch-vm/src/extensions/scratch3_smartwheel');
const packageSource = readFileSync(guiPackage, 'utf8');
const windowsPackageSource = packageSource.replace(
    '"build:dev": "BUILD_TYPE=dev webpack"',
    '"build:dev": "cross-env BUILD_TYPE=dev webpack"'
);
if (packageSource === windowsPackageSource) throw new Error('Scratch build:dev script did not match the pinned version.');
mkdirSync(extension);
copyFileSync(new URL('./smartwheel/index.js', import.meta.url), join(extension, 'index.js'));
writeFileSync(manager, managerSource);
writeFileSync(library, librarySource);
writeFileSync(guiPackage, windowsPackageSource);
installBoardStatus(root);
