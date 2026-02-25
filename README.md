# Relay Equipment Manager (REM) MCP Server

MCP server for controlling hardware relays, sensors, and GPIO via [Relay Equipment Manager](https://github.com/rstrouse/relayEquipmentManager).

## Features

This MCP server provides 20+ tools to control hardware interfaces:

### Trigger Tools (Inputs)
- `rem_get_triggers` - List all configured triggers/inputs
- `rem_get_trigger_state` - Get state of a specific trigger

### Feed Tools (Outputs)
- `rem_get_feeds` - List all configured feeds/outputs
- `rem_get_feed_state` - Get state of a specific feed
- `rem_set_feed` - Set a feed value
- `rem_toggle_relay` - Toggle a relay output

### GPIO Tools
- `rem_get_gpio_pins` - List GPIO pins
- `rem_set_gpio_pin` - Set GPIO pin state (HIGH/LOW)
- `rem_get_gpio_pin` - Read GPIO pin state

### I2C Device Tools
- `rem_get_i2c_devices` - List I2C devices (relay boards, ADCs, sensors)
- `rem_get_i2c_device` - Get device status
- `rem_set_i2c_relay` - Control I2C relay board
- `rem_get_i2c_adc_value` - Read ADC channel value

### SPI Device Tools
- `rem_get_spi_devices` - List SPI devices (ADCs like MCP3008)
- `rem_get_spi_adc_value` - Read SPI ADC value

### Connection Manager
- `rem_get_connections` - List trigger→feed connections
- `rem_create_connection` - Create automation connection
- `rem_delete_connection` - Delete connection

### System Tools
- `rem_get_system_info` - System information
- `rem_get_all_states` - All triggers and feeds state

## Supported Hardware

### I2C Devices
- Sequent Microsystems (MEGA-IND, MEGA-BAS)
- MCP23017/MCP23008 relay boards
- ADS1115/ADS1015 ADCs
- Atlas Scientific sensors (pH, ORP, RTD, pressure)

### SPI Devices
- MCP3008, MCP3004, MCP3002 ADCs
- MCP3208, MCP3204, MCP3202 ADCs
- MCP3304, MCP3302 ADCs

### GPIO
- Raspberry Pi GPIO pins
- BeagleBone GPIO pins

## Installation

Already installed! Dependencies are in `.venv/`

## Configuration

Edit `.env` to configure your REM URL:

```bash
# REM URL
REM_URL=http://localhost:8080

# Timeout in seconds
REM_TIMEOUT=30
```

## Usage

The server is automatically started by your MCP client. You can:

- **Control relays**: "Turn on relay 3 on the pool equipment board"
- **Read sensors**: "What's the current reading on ADC channel 0?"
- **Monitor GPIO**: "Check the state of GPIO pin 17"
- **Create automations**: "Create a connection from flow sensor to pump relay"

## Use Cases

- Pool automation (valves, heaters, pumps)
- Home automation relays
- Industrial I/O control
- Sensor monitoring
- Custom hardware integration

## Troubleshooting

**Connection errors**: Verify `REM_URL` is correct and REM is running.

**Device not found**: Ensure I2C/SPI buses are enabled in your OS and devices are properly connected.

**GPIO errors**: GPIO operations require appropriate permissions (may need sudo or gpio group).
