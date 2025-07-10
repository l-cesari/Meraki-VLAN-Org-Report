# Meraki app to verify switchport vlan segmentation problems

# Import necessary libraries
import meraki
import json

# Assign variables or import from file or OS
from config import API_KEY, serial, organization_id

# Initialize the Meraki Dashboard API
dashboard = meraki.DashboardAPI(API_KEY, output_log=False)


def getOrganizationDevices(organization_id, total_pages='all'):
    """
    Wrapper for the getOrganizationDevices API call.

    :param organization_id: The ID of the organization
    :param total_pages: The number of pages to retrieve. If set to 'all', all
        pages are retrieved.
    :return: The API response
    """
    return dashboard.organizations.getOrganizationDevices(
        organization_id, total_pages=total_pages
    )


def extractSwitches(response):
    """
    Extracts switch devices from a list of devices returned by the Meraki API.

    :param response: The response from the Meraki API
    :return: A list of switch devices
    """
    return [device for device in response if 'ms' in device['model'].lower()]


def getDeviceClients(serial):
    """
    Wrapper for the getDeviceClients API call.

    :param serial: The serial number of the device
    :return: The API response
    """
    return dashboard.devices.getDeviceClients(serial)


def format_clients(clients):
    """
    Formats a list of clients into a dictionary of switchports and clients.

    :param clients: A list of clients
    :return: A dictionary of switchports and clients
    """
    formatted_clients = {}
    for client in clients:
        switchport = client["switchport"]
        if switchport in formatted_clients:
            formatted_clients[switchport].append(
                {
                    "description": client["description"],
                    "mac": client["mac"],
                    "ip": client["ip"],
                }
            )
        else:
            formatted_clients[switchport] = [
                {
                    "description": client["description"],
                    "mac": client["mac"],
                    "ip": client["ip"],
                }
            ]

    return formatted_clients


def write_to_file(clients, filename):
    """
    Writes a dictionary of switchports and clients to a JSON file.

    :param clients: A dictionary of switchports and clients
    :param filename: The name of the file to write to
    """
    with open(filename, "w") as f:
        json.dump(clients, f, indent=4, separators=(",", ": "))



def getSwitchports(port_id):
    """
    Returns a list of switchports from a dictionary of switchports and clients.

    :param clients: A dictionary of switchports and clients
    :return: A list of switchports
    """
    response = dashboard.switch.getDeviceSwitchPort(serial, port_id)
    return 


# Step 5: Iterate through switchports to get more details
def main():
    """
    Main function for the script.
    """
    # Step 1: Get organization devices and extract switch devices
    devices = getOrganizationDevices(organization_id)
    switches = extractSwitches(devices)

    # Step 2: Get recents clients for each switch
    for switch in switches:
        clients = getDeviceClients(switch["serial"])
        formatted_clients = format_clients(clients)

        # Step 4: Verify whereas clients are on the same switchport
        multiClentsPorts = {key for key, value in formatted_clients.items() if len(value) > 1}
        
        # Step 5: Get lldp and cdp details for the relevant switches
        topology_data = dashboard.switch.getOrganizationSwitchPortsTopologyDiscoveryByDevice(
            organization_id, total_pages='all', timespan=60 * 60 * 24, serial=switch["serial"]
        )

        # Step 6: Add lldp and cdp details to json file of the relative switch
        for port in topology_data['items'][0]['ports']:
            if port['portId'] in multiClentsPorts:
                if port['portId'] not in formatted_clients:
                    formatted_clients[port['portId']] = []
                formatted_clients[port['portId']].append(
                    {
                        'lldp': port['lldp'],
                        'cdp': port['cdp']
                    }
                )

        write_to_file(formatted_clients, f"{switch['serial']}.json")
                




if __name__ == '__main__':
    main()
