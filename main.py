import sys
from modules.network.simple_chat import SimpleChat
from modules.network.echo_test import EchoTest
from modules.network.sntp_client import SNTPClient
from modules.network.error_management import ErrorManagement
from modules.network.advanced_io import AdvancedIO
from modules.network.proxy_server import ProxyServer
from modules.system.machine_info import MachineInfo
from modules.system.threading_examples import ThreadingExamples

class NetworkApp:
    def __init__(self):
        self.modules = {
            '1': ('Machine Info', MachineInfo),
            '2': ('Echo Test', EchoTest),
            '3': ('SNTP Time', SNTPClient),
            '4': ('Simple Chat', SimpleChat),
            '5': ('Error Management', ErrorManagement),
            '6': ('Threading', ThreadingExamples),
            '7': ('Advanced I/O', AdvancedIO),
            '8': ('Proxy Server', ProxyServer),
            '9': ('Exit', None)
        }

    def display_menu(self):
        print("\n" + "="*50)
        print("    Network Programming Project")
        print("="*50)
        for key, (name, _) in self.modules.items():
            print(f"{key}. {name}")
        print("="*50)

    def run(self):
        while True:
            self.display_menu()
            choice = input("\nChoice (1-9): ").strip()
            
            if choice == '9':
                print("\nThank you for using Network Programming Project!")
                break
            elif choice in self.modules:
                module_name, module_class = self.modules[choice]
                print(f"\n--- {module_name} ---")
                try:
                    if module_class:
                        module = module_class()
                        module.run()
                    else:
                        print("Invalid module selected.")
                except Exception as e:
                    print(f"Error: {module_name} could not be executed - {e}")
                input("\nPress Enter to continue...")
            else:
                print("Invalid choice. Please enter a number between 1-9.")

def main():
    try:
        app = NetworkApp()
        app.run()
    except KeyboardInterrupt:
        print("\n\nApplication stopped by user.")
        sys.exit(0)
    except Exception as e:
        print(f"Application error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()