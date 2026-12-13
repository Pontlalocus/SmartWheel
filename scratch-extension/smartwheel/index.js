const ArgumentType = require('../../extension-support/argument-type');
const BlockType = require('../../extension-support/block-type');

const MAX_PULSES = 32;

class SmartWheel {
    constructor () {
        this.pulses = [];
        this.message = 'Add an LED pulse to start.';
    }

    getInfo () {
        return {
            id: 'smartwheel',
            name: 'SmartWheel Arduino',
            blocks: [
                {opcode: 'clear', blockType: BlockType.COMMAND, text: 'clear Arduino program'},
                {
                    opcode: 'pulse',
                    blockType: BlockType.COMMAND,
                    text: 'add LED pulse for [MS] milliseconds',
                    arguments: {MS: {type: ArgumentType.NUMBER, defaultValue: 500}}
                },
                {opcode: 'download', blockType: BlockType.COMMAND, text: 'download Arduino sketch'},
                {opcode: 'openIde', blockType: BlockType.COMMAND, text: 'open sketch in Arduino IDE'},
                {opcode: 'openFolder', blockType: BlockType.COMMAND, text: 'open Arduino sketch folder'},
                {opcode: 'status', blockType: BlockType.REPORTER, text: 'Arduino export status'}
            ]
        };
    }

    clear () {
        this.pulses = [];
        this.message = 'Program cleared.';
    }

    pulse ({MS}) {
        const milliseconds = Number(MS);
        if (!Number.isInteger(milliseconds) || milliseconds < 100 || milliseconds > 5000) {
            this.message = 'Use a whole number from 100 to 5000 milliseconds.';
            return;
        }
        if (this.pulses.length >= MAX_PULSES) {
            this.message = 'Program is full. Clear it to start over.';
            return;
        }
        this.pulses.push(milliseconds);
        this.message = `${this.pulses.length} LED pulses ready.`;
    }

    sketch () {
        const pulses = this.pulses.map(milliseconds =>
            `  digitalWrite(LED_BUILTIN, HIGH);
  delay(${milliseconds}UL);
  digitalWrite(LED_BUILTIN, LOW);
  delay(500UL);`);
        return `// SmartWheel Nano deployment demo
void setup() {
  pinMode(5, OUTPUT);
  pinMode(6, OUTPUT);
  digitalWrite(5, LOW);
  digitalWrite(6, LOW);
  pinMode(LED_BUILTIN, OUTPUT);
}

void loop() {
${pulses.join('\n')}
}
`;
    }

    download () {
        if (!this.pulses.length) {
            this.message = 'Add an LED pulse before downloading.';
            return;
        }
        const url = URL.createObjectURL(new Blob([this.sketch()], {type: 'text/plain'}));
        const link = document.createElement('a');
        link.href = url;
        link.download = 'SmartWheelDemo.ino';
        link.click();
        setTimeout(() => URL.revokeObjectURL(url), 1000);
        this.message = 'Download requested. Check your browser downloads.';
    }

    status () {
        return this.message;
    }

    openIde () {
        return this.openSketch('ide');
    }

    openFolder () {
        return this.openSketch('folder');
    }

    async openSketch (destination) {
        if (!this.pulses.length) {
            this.message = 'Add an LED pulse before opening the sketch.';
            return;
        }
        try {
            const response = await fetch('http://127.0.0.1:8602/open', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({
                    destination,
                    sketch: this.sketch(),
                    port: localStorage.getItem('smartwheel.nanoPort') || undefined,
                    processor: localStorage.getItem('smartwheel.nanoProcessor') || 'atmega328old'
                })
            });
            const result = await response.json();
            this.message = result.message;
        } catch {
            this.message = 'Start the local SmartWheel launcher and try again.';
        }
    }
}

module.exports = SmartWheel;
