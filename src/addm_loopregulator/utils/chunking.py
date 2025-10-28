"""Response chunking and file assembly utilities."""
import time
from typing import List, Dict
from pathlib import Path

class ResponseAssembler:
    """Handle response chunking and file assembly."""

    def __init__(
        self,
        output_dir: str = "data/outputs",
        chunk_size: int = 32768,  # 32KB
        file_prefix: str = "loop_response"
    ):
        self.output_dir = Path(output_dir)
        self.chunk_size = chunk_size
        self.file_prefix = file_prefix
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def save_chunked_response(
        self,
        content: str,
        workflow_id: str,
        metadata: Dict = None
    ) -> List[str]:
        """Save content as chunked files and return saved file paths."""
        if not content.strip():
            return []

        chunks = self._chunk_content(content)
        saved_files = []

        for i, chunk in enumerate(chunks):
            filename = f"{self.file_prefix}_{workflow_id}_chunk_{i+1}.txt"
            filepath = self.output_dir / filename

            chunk_content = self._format_chunk(chunk, i+1, len(chunks), metadata)

            try:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(chunk_content)
                saved_files.append(str(filepath))
                print(f"Saved chunk {i+1}/{len(chunks)}: {filepath}")
            except Exception as e:
                print(f"Failed to save chunk {i+1}: {e}")

        return saved_files

    def _chunk_content(self, content: str) -> List[str]:
        """Split content into chunks of specified size."""
        chunks = []
        remaining = content

        while len(remaining) > self.chunk_size:
            chunk_end = self._find_chunk_break(remaining, self.chunk_size)
            chunk = remaining[:chunk_end]
            chunks.append(chunk)
            remaining = remaining[chunk_end:].lstrip()

        if remaining:
            chunks.append(remaining)

        return chunks

    def _find_chunk_break(self, text: str, max_size: int) -> int:
        """Find optimal break point for chunking."""
        if len(text) <= max_size:
            return len(text)

        # Look for paragraph breaks first
        for char in ['\n\n', '\n', '. ', '? ', '! ']:
            pos = text.rfind(char, 0, max_size)
            if pos > max_size * 0.7:  # Accept if > 70% of chunk
                return pos + len(char) if char in ['. ', '? ', '! '] else pos + len(char)

        # Fallback: find word boundary
        pos = text.rfind(' ', 0, max_size)
        return pos if pos > 0 else max_size

    def _format_chunk(self, content: str, chunk_num: int, total_chunks: int, metadata: Dict = None) -> str:
        """Format chunk with header information."""
        import time
        header = f"""ADDM Loop Regulator Response Chunk
Workflow ID: N/A
Chunk: {chunk_num}/{total_chunks}
Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}
---

"""

        if metadata:
            meta_str = "\n".join(f"{k}: {v}" for k, v in metadata.items())
            header = header.replace("Workflow ID: N/A", f"Workflow ID: {metadata.get('workflow_id', 'N/A')}")
            header = header.replace("---\n\n", f"---\n\nMetadata:\n{meta_str}\n\n")

        return header + content
