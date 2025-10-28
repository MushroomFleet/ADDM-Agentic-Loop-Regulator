"""ADDM-powered loop regulator for workflow modes."""
from typing import Optional, Dict, Any, List
import time
import uuid

from .ddm import MultiAlternativeDDM, DDMConfig
from .llm import OpenRouterClient
from .models import ActionCandidate, DecisionMode, DDMOutcome
from .utils.context import ContextManager
from .utils.chunking import ResponseAssembler
from .tools import generate_research_actions, generate_news_actions

class LoopRegulator:
    """ADDM-powered loop regulator for workflow modes."""

    def __init__(
        self,
        api_key: str,
        workflow_mode: str = "research_assembly",
        max_iterations: int = 10,
        confidence_threshold: float = 0.75,
        context_threshold: int = 32768,
        chunk_size: int = 32768,
        ddm_config: Optional[DDMConfig] = None
    ):
        self.workflow_mode = workflow_mode
        self.max_iterations = max_iterations
        self.confidence_threshold = confidence_threshold

        # Initialize components
        self.llm = OpenRouterClient(api_key=api_key)
        self.ddm = MultiAlternativeDDM(ddm_config or DDMConfig())

        # Initialize workflow components
        self.context_manager = ContextManager(context_threshold)
        self.response_assembler = ResponseAssembler(chunk_size=chunk_size)
        self.workflow_id = str(uuid.uuid4())[:8]

    def execute_workflow(
        self,
        initial_prompt: str,
        output_prefix: str = "loop_response"
    ) -> Dict[str, Any]:
        """Execute complete workflow with loop regulation."""

        print(f"Starting {self.workflow_mode} workflow: '{initial_prompt[:50]}...'")

        # Initialize
        iteration = 0
        all_responses = []
        accumulated_content = ""
        final_decision = None

        # Initial LLM call
        current_input = initial_prompt
        iteration += 1

        llm_response = self.llm.complete(
            messages=[{"role": "user", "content": current_input}],
            temperature=0.7,
            max_tokens=2000
        )['choices'][0]['message']['content']

        accumulated_content += llm_response
        all_responses.append(llm_response)

        # Loop regulation
        while iteration < self.max_iterations:
            print(f"Loop iteration {iteration}: analyzing content quality...")

            # Generate loop control actions
            loop_actions = self._generate_loop_decisions(
                current_content=llm_response,
                accumulated_content=accumulated_content,
                iteration=iteration
            )

            # Debug: log the generated actions
            for action in loop_actions:
                print(f"  Action: {action.name} (score: {action.evidence_score:.2f})")

            # Use ADDM to decide between our ternary actions
            outcome = self.ddm.simulate_decision(loop_actions, mode="racing")

            # Map outcome to our decision names
            decision = loop_actions[outcome.selected_index].name
            confidence = outcome.confidence

            print(".3f")

            # Termination conditions
            if confidence > self.confidence_threshold:
                print(".2%")
                final_decision = decision
                break

            if decision == "Complete Research Assembly" or decision == "Complete News Analysis":
                print(f"Completion decision reached: {decision}")
                final_decision = decision
                break

            # Execute enhancement
            print(f"Continuing loop with enhancement decision: {decision}")
            next_prompt = self._generate_enhancement_prompt(decision, llm_response, iteration)
            if not next_prompt:
                print("No enhancement prompt generated - terminating")
                break

            # Get enhanced response
            iteration += 1
            current_input = next_prompt
            print(f"Generated next prompt for iteration {iteration}")

            llm_response = self.llm.complete(
                messages=[{"role": "user", "content": current_input}],
                temperature=0.7,
                max_tokens=2000
            )['choices'][0]['message']['content']

            accumulated_content += "\n\n" + llm_response
            all_responses.append(llm_response)
            print(f"Completed iteration {iteration}, response length: {len(llm_response)}")

        # Final assembly
        self.response_assembler.file_prefix = output_prefix
        final_files = self.response_assembler.save_chunked_response(
            content=accumulated_content,
            workflow_id=self.workflow_id,
            metadata={
                'workflow_mode': self.workflow_mode,
                'iterations': iteration,
                'final_decision': final_decision or 'max_iterations_reached',
                'confidence_threshold': self.confidence_threshold,
                'total_chars': len(accumulated_content)
            }
        )

        result = {
            'workflow_id': self.workflow_id,
            'iterations': iteration,
            'final_decision': final_decision,
            'total_chars': len(accumulated_content),
            'chunked_files': final_files,
            'all_responses': all_responses,
            'context_summary': self.context_manager._get_full_context()
        }

        print(f"Workflow complete: {iteration} iterations, {len(final_files)} chunks")
        return result

    def _generate_loop_decisions(
        self,
        current_content: str,
        accumulated_content: str,
        iteration: int
    ) -> List[ActionCandidate]:
        """Generate workflow-specific loop control actions."""

        if self.workflow_mode == "research_assembly":
            return generate_research_actions(current_content, iteration)
        elif self.workflow_mode == "news_analysis":
            return generate_news_actions(current_content, iteration)
        else:
            # Fallback to generic actions
            return [
                ActionCandidate(name="Enhance Response", evidence_score=0.6),
                ActionCandidate(name="Research More", evidence_score=0.4),
                ActionCandidate(name="Complete", evidence_score=0.7)
            ]

    def _generate_enhancement_prompt(
        self,
        decision: str,
        current_response: str,
        iteration: int
    ) -> Optional[str]:
        """Generate enhancement prompt based on decision."""

        base_prompt = f"Previous response (iteration {iteration-1}):\n{current_response}\n\nEnhance by:"

        if "enhance" in decision.lower() or "research" in decision.lower():
            if self.workflow_mode == "research_assembly":
                return f"{base_prompt} conducting deeper research into scientific validation and evidence quality."
            elif self.workflow_mode == "news_analysis":
                return f"{base_prompt} adding background context and analysis to this news item."
        elif "complete" in decision.lower():
            return None  # No more enhancements needed

        return None
