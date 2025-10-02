import React, { useState } from 'react';
import './editor.css';

const TextEditor: React.FC = () => {
    const [text, setText] = useState<string>('');
    const [undoStack, setUndoStack] = useState<string[]>(['']);
    const [redoStack, setRedoStack] = useState<string[]>([]);

    const handleChange = (event: React.ChangeEvent<HTMLTextAreaElement>) => {
        const newText = event.target.value;
        setText(newText);
        saveState(newText);
    };

    const saveState = (currentText: string) => {
        if (undoStack[undoStack.length - 1] !== currentText) {
            setUndoStack([...undoStack, currentText]);
            setRedoStack([]);
        }
    };

    const undo = () => {
        if (undoStack.length > 1) {
            const lastState = undoStack.pop()!;
            setRedoStack([lastState, ...redoStack]);
            setUndoStack([...undoStack]);
            setText(undoStack[undoStack.length - 1]);
        } else {
            alert('Nothing to undo!');
        }
    };

    const redo = () => {
        if (redoStack.length > 0) {
            const state = redoStack[0];
            setUndoStack([...undoStack, state]);
            setRedoStack(redoStack.slice(1));
            setText(state);
        } else {
            alert('Nothing to redo!');
        }
    };

    return (
        <div className="text-editor">
            <textarea
                value={text}
                onChange={handleChange}
                rows={10}
                cols={50}
                placeholder="Type here..."
            />
            <div className="button-container">
                <button onClick={undo}>Undo</button>
                <button onClick={redo}>Redo</button>
            </div>
        </div>
    );
};

export default TextEditor;