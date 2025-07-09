# Switchport Analyzer

## Overview

This project is a Python script that analyzes switchport configurations to identify potential issues with VLAN segmentation. It uses the Meraki API to retrieve switchport information and detects multiple MAC addresses on the same port, which can cause traffic disruption in VLAN segmentation.

## Purpose

The goal of this project is to help network administrators identify potential issues with VLAN segmentation by analyzing switchport configurations and detecting multiple MAC addresses on the same port.

## Features

* Retrieves switchport information using the Meraki API
* Analyzes switchport configurations to detect multiple MAC addresses on the same port
* Provides a report highlighting potential issues with VLAN segmentation

## Requirements

* Python 3.x
* Meraki API key (obtained from the Meraki dashboard)
* Meraki API library (installed via pip: `pip install meraki`)

## Usage

1. Clone this repository to your local machine.
2. Install the required libraries by running `pip install meraki`.
3. Create a `config.py` file with your Meraki API key, organization ID, and serial number:
```python
API_KEY = 'your_api_key_here'
organization_id = 'your_organization_id_here'
serial = 'your_serial_number_here'


4. Run the script using python vlanMigrationChecker.py.
5. The script will retrieve switchport information and analyze the configurations.
6. A report will be generated in JSON format for each switch, highlighting potential issues with VLAN segmentation.


Output
The report will be saved as a JSON file for each switch, with the following format:

{
    "switchport": [
        {
            "description": "Port 1",
            "mac": "AA:BB:CC:DD:EE:FF",
            "ip": "192.168.1.10"
        },
        {
            "lldp": [
                {
                    "name": "Port ID",
                    "value": "AA:BB:CC:DD:EE:FF"
                },
                {
                    "name": "Chassis ID",
                    "value": "name"
                }
            ],
            "cdp": [
                {
                    "name": "Platform",
                    "value": "Desk Pro"
                },
                {
                    "name": "Device ID",
                    "value": "XXXXXXXXX"
                },
                {
                    "name": "Port ID",
                    "value": "eth0"
                },
                {
                    "name": "Address",
                    "value": "192.168.1.10"
                },
                {
                    "name": "Version",
                    "value": "ce11.31"
                },
                {
                    "name": "Capabilities",
                    "value": "VoIP phone"
                }
            ]
        }
    ]
}

Contributing
Contributions are welcome! If you'd like to contribute to this project, please fork the repository and submit a pull request with your changes.

License
This project is released under the MIT License.

Please review and modify the README.md template as needed to fit your project's specific requirements.