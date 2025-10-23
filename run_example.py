#!/usr/bin/env python3
"""
Example usage script for Network Diagnostic Tool
Demonstrates how to use each module programmatically
"""

import time
import threading
from modules.machine_info import MachineInfoModule
from modules.echo_test import EchoTestModule
from modules.sntp_client import SNTPModule
from modules.chat import ChatModule
from modules.error_management import ErrorManagementModule

def example_machine_info():
    """Example usage of Machine Information Module"""
    print("=== Machine Information Example ===")
    module = MachineInfoModule()
    
    # Get hostname
    hostname = module.get_hostname()
    print(f"Hostname: {hostname}")
    
    # Get IP addresses
    ip_addresses = module.get_ip_addresses()
    print(f"IP Addresses: {ip_addresses}")
    
    # Get system info
    system_info = module.get_system_info()
    print(f"System: {system_info['system']} {system_info['release']}")

def example_echo_test():
    """Example usage of Echo Test Module"""
    print("\n=== Echo Test Example ===")
    module = EchoTestModule()
    
    # Start server in background
    server_thread = threading.Thread(target=module.start_echo_server, daemon=True)
    server_thread.start()
    time.sleep(1)  # Wait for server to start
    
    # Run client test
    result = module.run_echo_client('localhost', 12345, "Hello Echo Test!")
    if result and result['success']:
        print("Echo test successful!")
    else:
        print("Echo test failed!")

def example_sntp_client():
    """Example usage of SNTP Client Module"""
    print("\n=== SNTP Client Example ===")
    module = SNTPModule()
    
    # Get time from NTP server
    result = module.get_ntp_time('pool.ntp.org')
    if result:
        ntp_time, server = result
        comparison = module.compare_with_local_time(ntp_time)
        print(f"Time from {server}: {ntp_time}")
        print(f"Time difference: {comparison['difference_seconds']:.3f} seconds")
    else:
        print("Failed to get time from NTP server")

def example_chat():
    """Example usage of Chat Module"""
    print("\n=== Chat Example ===")
    module = ChatModule()
    
    # Start server in background
    server_thread = threading.Thread(target=module.start_chat_server, daemon=True)
    server_thread.start()
    time.sleep(1)  # Wait for server to start
    
    # Send a test message
    test_message = "Hello from example chat!"
    module.log_message(test_message, "Example")
    
    print("Chat example completed (server running in background)")

def example_error_management():
    """Example usage of Error Management Module"""
    print("\n=== Error Management Example ===")
    module = ErrorManagementModule()
    
    # Display current settings
    module.display_socket_settings()
    
    # Test connection timeout
    print("Testing connection timeout...")
    module.test_connection_timeout()
    
    # Test error handling
    print("Testing error handling...")
    module.test_error_handling()

def main():
    """Run all examples"""
    print("Network Diagnostic Tool - Example Usage")
    print("="*60)
    
    try:
        example_machine_info()
        example_echo_test()
        example_sntp_client()
        example_chat()
        example_error_management()
        
        print("\n" + "="*60)
        print("All examples completed successfully!")
        print("="*60)
        
    except Exception as e:
        print(f"Example execution error: {e}")

if __name__ == "__main__":
    main()

