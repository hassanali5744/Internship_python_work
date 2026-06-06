import sys
from typing import Dict, Any, Callable


class TerminalChatbotAgent:
    def __init__(self):
        # Tracking application state variables
        self.session_active: bool = True
        self.current_context: str = "ROOT"
        self.user_profile: Dict[str, Any] = {"name": "Guest", "account_checked": False}
        
        # Dictionary functional mapping matrix for state handling routing paths
        self.intent_router_map: Dict[str, Callable[[str], None]] = {
            "ROOT": self._process_root_state,
            "SUPPORT": self._process_support_tree,
            "ACCOUNT": self._process_account_tree
        }

    def normalize_input(self, user_raw_input: str) -> str:
        """Applies essential structural text transformations to user inputs."""
        if not user_raw_input:
            return ""
        # Lowercase conversion and safety trimming/character stripping
        return user_raw_input.strip().lower()

    def start_session_loop(self) -> None:
        """Drives the primary conversational runtime interface loop layer."""
        print("=========================================================")
        print("🤖 System Active: Welcome to Core Automata Assistant V2!")
        print("Type 'exit' or 'quit' at any prompt to terminate the session.")
        print("=========================================================\n")
        print("Bot: Hello! I am your automated agent. How can I assist you today?")
        print("     [Options: 1. Support Requests | 2. Account Information]")

        while self.session_active:
            try:
                # Capture and clean terminal input streams
                raw_input = input("\nYou: ")
                normalized = self.normalize_input(raw_input)

                # Universal Global Fallback Interrupter Checks
                if normalized in ["exit", "quit", "close"]:
                    self._graceful_shutdown()
                    continue

                if not normalized:
                    print("Bot: Input isolated empty. Please tell me how I can help you.")
                    continue

                # Route current tracking logic out dynamically via Intent Function Tables
                handler = self.intent_router_map.get(self.current_context, self._fallback_error_handler)
                handler(normalized)

            except (KeyboardInterrupt, EOFError):
                self._graceful_shutdown()

    def _process_root_state(self, user_input: str) -> None:
        """Evaluates entry intents at core baseline logic root layer."""
        if "support" in user_input or "1" in user_input or "help" in user_input:
            self.current_context = "SUPPORT"
            print("Bot: Entering [Support Tree]. What issue are you experiencing?")
            print("     [Options: 'hardware' troubleshooting | 'software' licenses | 'back' to main menu]")
        elif "account" in user_input or "2" in user_input or "profile" in user_input:
            self.current_context = "ACCOUNT"
            print("Bot: Entering [Account Management Tree]. Verify your authorization context.")
            print("     [Options: 'status' inspection | 'login' refresh | 'back' to main menu]")
        else:
            self._fallback_error_handler(user_input)

    def _process_support_tree(self, user_input: str) -> None:
        """Handles deep branch nested resolution workflows for system operations issues."""
        if "back" in user_input:
            self.current_context = "ROOT"
            print("Bot: Returned to Main Context. [Options: Support Requests | Account Info]")
        elif "hardware" in user_input:
            print("Bot: [Support Resolution] Please verify your terminal power cables and check connection link indicators.")
        elif "software" in user_input:
            print("Bot: [Support Resolution] Check for new system updates. If issues persist, clear application local caches.")
        else:
            print(f"Bot Info: Command '{user_input}' not recognized within Support. Please choose 'hardware', 'software', or 'back'.")

    def _process_account_tree(self, user_input: str) -> None:
        """Handles context states mapping credentials or profiling logs."""
        if "back" in user_input:
            self.current_context = "ROOT"
            print("Bot: Returned to Main Context. [Options: Support Requests | Account Info]")
        elif "status" in user_input:
            verification_status = "Verified Active" if self.user_profile["account_checked"] else "Pending Security Sync"
            print(f"Bot Account Log: Current Status is '{verification_status}' under identifier: '{self.user_profile['name']}'.")
        elif "login" in user_input:
            self.user_profile["account_checked"] = True
            print("Bot Security: Local user session authenticated successfully.")
        else:
            print(f"Bot Info: Instruction '{user_input}' has no target assignment. Try 'status', 'login', or 'back'.")

    def _fallback_error_handler(self, unrecognized_input: str) -> None:
        """Handles input mismatches gracefully without breaking the system loop."""
        print(f"Bot Graceful Fallback: I could not completely categorize '{unrecognized_input}'.")
        print("                       Could you please rephrase or pick an available option index numerical match?")

    def _graceful_shutdown(self) -> None:
        """Safely saves session state changes and exits the system loop."""
        print("\nBot: Thank you for utilizing Core Automata. Synchronizing logs... Session terminated.")
        self.session_active = False
        sys.exit(0)


# Module Verification Driver Execution
if __name__ == "__main__":
    # Create instance and startup the interactive bot interface engine
    bot_agent = TerminalChatbotAgent()
    bot_agent.start_session_loop()