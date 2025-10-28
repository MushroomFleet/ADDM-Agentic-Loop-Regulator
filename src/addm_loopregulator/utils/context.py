"""Dynamic context management for loop iterations."""
import time
from typing import List

class ContextManager:
    """Dynamic context management for loop iterations."""

    def __init__(self, full_context_threshold: int = 32768):
        self.full_context_threshold = full_context_threshold
        self.iterations: List[dict] = []
        self.total_chars = 0

    def add_iteration(self, content: str, iteration_id: int, llm_client=None) -> str:
        """Add content from a loop iteration and return appropriate context."""
        iteration_data = {
            'id': iteration_id,
            'content': content,
            'chars': len(content),
            'timestamp': time.time()
        }
        self.iterations.append(iteration_data)
        self.total_chars += len(content)

        if self.total_chars <= self.full_context_threshold:
            return self._get_full_context()
        else:
            return self._get_summarized_context(llm_client)

    def _get_full_context(self) -> str:
        """Get complete context from all iterations."""
        return "\n\n".join([
            f"Iteration {it['id']}: {it['content'][:200]}..."
            for it in self.iterations
        ])

    def _get_summarized_context(self, llm_client) -> str:
        """Generate summarized context for long histories."""
        if not llm_client:
            return self._get_truncated_context()

        prompt = f"""Summarize this conversation history:

{self._format_context_for_summary()}

Provide a concise summary focusing on key decisions and information gaps."""

        try:
            response = llm_client.complete(
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
                max_tokens=1000
            )
            return response['choices'][0]['message']['content']
        except Exception as e:
            print(f"LLM summarization failed: {e}")
            return self._get_truncated_context()

    def _format_context_for_summary(self) -> str:
        """Format context for summarization."""
        return "\n".join([
            f"Iteration {it['id']} ({it['chars']} chars): {it['content'][:500]}"
            for it in self.iterations[-5:]  # Last 5 iterations
        ])

    def _get_truncated_context(self) -> str:
        """Fallback truncation-based context."""
        recent_iterations = self.iterations[-3:]  # Last 3 iterations
        return "\n\n".join([
            f"Recent Iteration {it['id']}: {it['content'][-1000:]}"  # Last 1000 chars
            for it in recent_iterations
        ])
