import {readFileSync, copyFileSync, writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {fileURLToPath} from 'node:url';

export function installBoardStatus (root) {
    const container = join(root, 'packages/scratch-gui/src/containers');
    const blocksPath = join(container, 'blocks.jsx');
    let source = readFileSync(blocksPath, 'utf8');
    if (!source.includes("import SmartWheelBoardStatus ")) {
        const edits = [
            ["import BlocksComponent from '../components/blocks/blocks.jsx';",
                "\nimport SmartWheelBoardStatus from './smartwheel-board-status.jsx';"],
            ['    handleExtensionAdded (categoryInfo) {',
                "\n        if (categoryInfo.id === 'smartwheel') this.setState({smartWheelBoardStatus: true});"],
            ['    handleCategorySelected (categoryId) {',
                "\n        if (categoryId === 'smartwheel') this.setState({smartWheelBoardStatus: true});"],
            ['                {this.state.prompt ? (',
                "before:                {this.state.smartWheelBoardStatus && (\n" +
                "                    <SmartWheelBoardStatus onClose={() => this.setState({smartWheelBoardStatus: false})} />\n" +
                "                )}\n"]
        ];
        for (const [anchor, addition] of edits) {
            if (source.split(anchor).length !== 2) throw new Error(`Missing or ambiguous Scratch anchor: ${anchor}`);
            source = source.replace(anchor, addition.startsWith('before:') ?
                addition.slice(7) + anchor : anchor + addition);
        }
        writeFileSync(blocksPath, source);
    }
    copyFileSync(new URL('./board-status.jsx', import.meta.url), join(container, 'smartwheel-board-status.jsx'));
    copyFileSync(new URL('./smartwheel-board-status.css', import.meta.url), join(container, 'smartwheel-board-status.css'));
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
    if (!process.argv[2]) throw new Error('Pass the Scratch editor checkout directory.');
    installBoardStatus(process.argv[2]);
}
