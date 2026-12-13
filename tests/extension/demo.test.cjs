const assert = require('node:assert/strict');
const {readFileSync, mkdirSync, writeFileSync} = require('node:fs');
const {test} = require('node:test');
const {runInNewContext} = require('node:vm');

function extension () {
    const module = {};
    const source = readFileSync('scratch-extension/smartwheel/index.js', 'utf8');
    runInNewContext(source, {module, require: () => ({COMMAND: 'command', REPORTER: 'reporter', NUMBER: 'number'})});
    return new module.exports();
}

test('registers the SmartWheel category and renders the selected LED timing', () => {
    const demo = extension();
    assert.equal(demo.getInfo().id, 'smartwheel');
    demo.pulse({MS: 500});
    demo.pulse({MS: 250});
    const sketch = demo.sketch();
    assert.match(sketch, /digitalWrite\(5, LOW\)/);
    assert.match(sketch, /digitalWrite\(6, LOW\)/);
    assert.match(sketch, /delay\(500UL\)[\s\S]*delay\(250UL\)/);
    if (process.env.SMARTWHEEL_DEMO_DIR) {
        mkdirSync(process.env.SMARTWHEEL_DEMO_DIR, {recursive: true});
        writeFileSync(require('node:path').join(process.env.SMARTWHEEL_DEMO_DIR, 'SmartWheelDemo.ino'), sketch);
    }
});

test('rejects invalid timing, bounds the program and clears it', () => {
    const demo = extension();
    demo.download();
    assert.match(demo.status(), /before downloading/);
    demo.pulse({MS: '32); evil();'});
    assert.match(demo.status(), /whole number/);
    assert.doesNotMatch(demo.sketch(), /evil/);
    for (let i = 0; i < 33; i++) demo.pulse({MS: 100});
    assert.match(demo.status(), /full/);
    assert.equal((demo.sketch().match(/delay\(100UL\)/g) || []).length, 32);
    demo.clear();
    assert.doesNotMatch(demo.sketch(), /delay/);
});
