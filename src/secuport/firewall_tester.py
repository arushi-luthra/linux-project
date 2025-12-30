import nmap
import json
import argparse 

def load_test_cases():
    try:
        with open('test_cases.json') as f:
            return json.load(f)['test_suite']
    except FileNotFoundError:
        print("test_cases.json not found.  Running without test cases.")
        return []

def scan_ports(target='127.0.0.1', ports='1-100', test=None):
    try:
        scanner = nmap.PortScanner()
        print(f"Scanning {target} on ports {ports}...")

        scanner.scan(target, ports, arguments='-sT')

        if scanner.all_hosts():
            host = scanner.all_hosts()[0]
            print(f"\nScan report for {host}")
            for proto in scanner[host].all_protocols():
                print(f"Protocol: {proto}")

                
                if test: 
                    for port, expected_state in test['expected'].items():
                        actual_state = scanner[host][proto][int(port)]['state']
                        if actual_state == expected_state:
                            print(f"✅ Port {port}: {actual_state} (Expected: {expected_state})")
                        else:
                            print(f"❌ Port {port}: {actual_state} (Expected: {expected_state})")
                else:
                    
                    for port in scanner[host][proto].keys():
                        state = scanner[host][proto][port]['state']
                        print(f"Port {port}: {state}")

    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Firewall Tester")
    parser.add_argument("target", nargs="?", default="127.0.0.1", help="Target IP address")
    parser.add_argument("ports", nargs="?", default="1-100", help="Port range")
    args = parser.parse_args()

    if __name__ == "__main__": 
        test_cases = load_test_cases()

        for test in test_cases:
            print(f"\n🔍 Running: {test['name']}")
            scan_ports(
                target=args.target,  
                ports=args.ports, 
                test=test
            )
    else: 
        scan_ports(args.target, args.ports)
