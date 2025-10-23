import sys
from modules.network.simple_chat import SimpleChat
from modules.network.echo_test import EchoTest
from modules.network.sntp_client import SNTPClient
from modules.network.error_management import ErrorManagement
from modules.system.machine_info import MachineInfo

def test_machine_info():
    # Test machine information module functionality
    print("\n" + "="*50)
    print("MACHINE INFORMATION TEST")
    print("="*50)
    
    try:
        module = MachineInfo()
        module.get_basic_info()
        module.get_system_info()
        print("Machine Information test completed")
        return True
    except Exception as e:
        print(f"Machine Information test failed: {e}")
        return False

def test_echo_test():
    # Test echo server/client functionality
    print("\n" + "="*50)
    print("ECHO TEST")
    print("="*50)
    
    try:
        module = EchoTest()
        success = module.run_test()
        if success:
            print("Echo Test completed successfully")
        else:
            print("Echo Test failed")
        return success
    except Exception as e:
        print(f"Echo Test failed: {e}")
        return False

def test_sntp_client():
    # Test SNTP time synchronization functionality
    print("\n" + "="*50)
    print("SNTP CLIENT TEST")
    print("="*50)
    
    try:
        module = SNTPClient()
        result = module.get_ntp_time('pool.ntp.org')
        if result:
            ntp_time, server = result
            module.compare_times(ntp_time)
            print("SNTP Client test completed")
            return True
        else:
            print("SNTP Client test failed")
            return False
    except Exception as e:
        print(f"SNTP Client test failed: {e}")
        return False

def test_error_management():
    # Test error handling and socket management
    print("\n" + "="*50)
    print("ERROR MANAGEMENT TEST")
    print("="*50)
    
    try:
        module = ErrorManagement()
        module.test_timeout()
        module.test_connection_errors()
        print("Error Management test completed")
        return True
    except Exception as e:
        print(f"Error Management test failed: {e}")
        return False

def run_all_tests():
    # Run comprehensive test suite for all modules
    print("Network Programming Project - Test Suite")
    print("="*60)
    
    test_results = []
    test_results.append(("Machine Information", test_machine_info()))
    test_results.append(("Echo Test", test_echo_test()))
    test_results.append(("SNTP Client", test_sntp_client()))
    test_results.append(("Error Management", test_error_management()))
    
    print("\n" + "="*60)
    print("TEST RESULTS SUMMARY")
    print("="*60)
    
    passed = 0
    total = len(test_results)
    
    for module_name, result in test_results:
        status = "PASS" if result else "FAIL"
        print(f"{module_name:20} {status}")
        if result:
            passed += 1
    
    print("="*60)
    print(f"Passed Tests: {passed}/{total}")
    print(f"Success Rate: {(passed/total)*100:.1f}%")
    print("="*60)
    
    return passed == total

def main():
    print("Starting Network Programming Project Tests...")
    print("Note: Some tests require network connection")
    
    try:
        success = run_all_tests()
        if success:
            print("\nAll tests completed successfully!")
            return 0
        else:
            print("\nSome tests failed. Check the output above.")
            return 1
    except KeyboardInterrupt:
        print("\n\nTests stopped by user.")
        return 1
    except Exception as e:
        print(f"\nTest suite error: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())