export type EditorState = {
    content: string;
    undoStack: string[];
    redoStack: string[];
};

export interface TextEditorProps {
    initialContent?: string;
}