import asyncio
from bleak import BleakClient, BleakScanner

# Replace with the Bluetooth address of your nRF5340
NRF5340_ADDRESS = "XX:XX:XX:XX:XX:XX"

# UUIDs for services and characteristics (replace with those used in your firmware)
SERVICE_UUID = "your-service-uuid"
CHARACTERISTIC_UUID = "your-characteristic-uuid"




async def connect_and_communicate():
    # Scan for devices
    print("Scanning for BLE devices...")
    devices = await BleakScanner.discover()

    for device in devices:
        print(f"Found device: {device.name} with address {device.address}")
        if device.address == NRF5340_ADDRESS:
            print("Found nRF5340 device. Attempting to connect...")

            async with BleakClient(device.address) as client:
                print("Connected to nRF5340!")
                
                # Check if the service is available
                services = await client.get_services()
                if SERVICE_UUID in [service.uuid for service in services]:
                    print(f"Service {SERVICE_UUID} found!")

                    # Read characteristic
                    data = await client.read_gatt_char(CHARACTERISTIC_UUID)
                    print(f"Data from characteristic: {data}")

                    # Write to characteristic (if applicable)
                    await client.write_gatt_char(CHARACTERISTIC_UUID, b'\x01')

                else:
                    print("Service not found on this device.")
            return
    print("nRF5340 device not found. Please check the address or connection.")

# Run the async function
asyncio.run(connect_and_communicate())
