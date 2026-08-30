import ipaddress

def calculate_subnet(ip_with_prefix):
    try:
        network = ipaddress.ip_network(ip_with_prefix, strict=False)
        
        print("=" * 45)
        print(f"       SUBNET ANALYSIS FOR: {ip_with_prefix}")
        print("=" * 45)
        print(f"Network Address      : {network.network_address}")
        print(f"Broadcast Address    : {network.broadcast_address}")
        print(f"Subnet Mask          : {network.netmask}")
        print(f"Wildcard Mask        : {network.hostmask}")
        
        hosts = list(network.hosts())
        if hosts:
            print(f"First Usable Host    : {hosts[0]}")
            print(f"Last Usable Host     : {hosts[-1]}")
            print(f"Total Usable Hosts   : {len(hosts)}")
        else:
            print("Total Usable Hosts   : 0 (Point-to-Point link or /32)")
            
        print("=" * 45)
        
    except ValueError as e:
        print(f"Error: Invalid IP or CIDR prefix. Details: {e}")

if __name__ == "__main__":
    print("--- Network Subnet Calculator ---")
    user_input = input("Enter IP with CIDR (e.g., 192.168.1.0/24 or 10.0.0.0/16): ")
    calculate_subnet(user_input if user_input else "192.168.1.0/24")
