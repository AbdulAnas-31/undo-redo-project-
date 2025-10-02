import React from 'react';
import TextEditor from './components/TextEditor';

const App: React.FC = () => {
    return (
        <div className="App">
            <h1>Text Editor with Undo/Redo</h1>
            <TextEditor />
        </div>
    );
};

export default App;