import React, {useEffect, useState} from 'react';
import PropTypes from 'prop-types';
import styles from './smartwheel-board-status.css';

export default function SmartWheelBoardStatus ({onClose}) {
    const [result, setResult] = useState(null);
    const [refresh, setRefresh] = useState(0);
    const [port, setPort] = useState(() => localStorage.getItem('smartwheel.nanoPort') || '');
    const [processor, setProcessor] = useState(() =>
        localStorage.getItem('smartwheel.nanoProcessor') || 'atmega328old');

    useEffect(() => {
        let active = true;
        let timer;
        const controller = new AbortController();
        async function detect () {
            try {
                const response = await fetch('http://127.0.0.1:8602/boards', {signal: controller.signal});
                const data = await response.json();
                if (active) setResult(response.ok ? data : {error: data.message});
            } catch {
                if (active) setResult({error: 'Start the SmartWheel launcher to detect boards.'});
            } finally {
                if (active) timer = setTimeout(detect, 4000);
            }
        }
        detect();
        return () => {
            active = false;
            controller.abort();
            clearTimeout(timer);
        };
    }, [refresh]);

    const boards = result?.boards || [];
    const candidates = boards.filter(board => board.kind !== 'other');
    const hasNano = boards.some(board => board.kind === 'nano');
    const hasCandidate = boards.some(board => board.kind === 'candidate');
    const headline = !result ? 'Scanning USB serial ports…' : result.error ||
        (hasNano ? 'Arduino Nano detected' : hasCandidate ? 'Possible Nano detected' : 'Connect your Arduino Nano by USB');

    return (
        <aside className={styles.panel} aria-label="SmartWheel board connection">
            <header className={styles.header}>
                <strong>Arduino connection</strong>
                <button type="button" onClick={onClose} aria-label="Close board status">×</button>
            </header>
            <div aria-live="polite" className={styles.heading}>{headline}</div>
            {boards.length > 0 && (
                <ul className={styles.ports}>
                    {boards.map(board => (
                        <li key={board.port}>
                            <span><strong>{board.name}</strong><small>{board.connector}</small></span>
                            <code>{board.port}</code>
                        </li>
                    ))}
                </ul>
            )}
            {hasCandidate && <p>A USB adapter can be shared by different boards. Confirm your Nano in Arduino IDE.</p>}
            {candidates.length > 0 && (
                <div className={styles.settings}>
                    <label>Upload port
                        <select value={port} onChange={event => {
                            setPort(event.target.value);
                            localStorage.setItem('smartwheel.nanoPort', event.target.value);
                        }}>
                            <option value="">Automatic when one Nano is detected</option>
                            {port && !candidates.some(board => board.port === port) && (
                                <option value={port}>{port} (disconnected)</option>
                            )}
                            {candidates.map(board => <option key={board.port} value={board.port}>{board.port}</option>)}
                        </select>
                    </label>
                    <label>Nano processor
                        <select value={processor} onChange={event => {
                            setProcessor(event.target.value);
                            localStorage.setItem('smartwheel.nanoProcessor', event.target.value);
                        }}>
                            <option value="atmega328old">ATmega328P (Old Bootloader)</option>
                            <option value="atmega328">ATmega328P</option>
                        </select>
                    </label>
                </div>
            )}
            {!result?.error && result && !boards.length && <p>Use a USB data cable. The list updates automatically.</p>}
            <button type="button" onClick={() => { setResult(null); setRefresh(value => value + 1); }}>Scan again</button>
        </aside>
    );
}

SmartWheelBoardStatus.propTypes = {onClose: PropTypes.func.isRequired};
