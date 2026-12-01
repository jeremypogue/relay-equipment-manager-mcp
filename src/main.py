#!/usr/bin/env python3
"""MCP Server for Relay Equipment Manager (REM)."""

import os
from typing import Any
import httpx
from fastmcp import FastMCP
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize FastMCP server
mcp = FastMCP("relay-equipment-manager")

# Configuration
REM_URL = os.getenv("REM_URL", "http://localhost:8080")
REM_TIMEOUT = int(os.getenv("REM_TIMEOUT", "30"))


async def api_request(method: str, endpoint: str, data: dict = None) -> dict[str, Any]:
    """Make an API request to REM."""
    url = f"{REM_URL}{endpoint}"
    async with httpx.AsyncClient(timeout=REM_TIMEOUT) as client:
        if method == "GET":
            response = await client.get(url)
        elif method == "POST":
            response = await client.post(url, json=data)
        elif method == "PUT":
            response = await client.put(url, json=data)
        elif method == "DELETE":
            response = await client.delete(url)
        else:
            raise ValueError(f"Unsupported HTTP method: {method}")
        
        response.raise_for_status()
        return response.json()


# ============================================================================
# TRIGGER TOOLS - Monitor inputs
# ============================================================================

@mcp.tool()
async def rem_get_triggers() -> dict[str, Any]:
    """Get all configured triggers (inputs) in REM."""
    return await api_request("GET", "/triggers")


@mcp.tool()
async def rem_get_trigger_state(trigger_id: str) -> dict[str, Any]:
    """
    Get the current state of a specific trigger.
    
    Args:
        trigger_id: Trigger identifier
    """
    return await api_request("GET", f"/trigger/{trigger_id}")


# ============================================================================
# FEED TOOLS - Control outputs
# ============================================================================

@mcp.tool()
async def rem_get_feeds() -> dict[str, Any]:
    """Get all configured feeds (outputs) in REM."""
    return await api_request("GET", "/feeds")


@mcp.tool()
async def rem_get_feed_state(feed_id: str) -> dict[str, Any]:
    """
    Get the current state of a specific feed.
    
    Args:
        feed_id: Feed identifier
    """
    return await api_request("GET", f"/feed/{feed_id}")


@mcp.tool()
async def rem_set_feed(feed_id: str, value: Any) -> dict[str, Any]:
    """
    Set the value of a feed (output).
    
    Args:
        feed_id: Feed identifier
        value: Value to set (boolean for relay, number for analog, etc.)
    """
    return await api_request("PUT", f"/feed/{feed_id}", {"value": value})


@mcp.tool()
async def rem_toggle_relay(feed_id: str) -> dict[str, Any]:
    """
    Toggle a relay output.
    
    Args:
        feed_id: Feed identifier for the relay
    """
    # Get current state
    current = await api_request("GET", f"/feed/{feed_id}")
    new_value = not current.get("value", False)
    return await api_request("PUT", f"/feed/{feed_id}", {"value": new_value})


# ============================================================================
# GPIO TOOLS - Direct GPIO control
# ============================================================================

@mcp.tool()
async def rem_get_gpio_pins() -> dict[str, Any]:
    """Get all configured GPIO pins."""
    return await api_request("GET", "/gpio/pins")


@mcp.tool()
async def rem_set_gpio_pin(pin: int, value: bool) -> dict[str, Any]:
    """
    Set GPIO pin state.
    
    Args:
        pin: GPIO pin number
        value: True for HIGH, False for LOW
    """
    return await api_request("PUT", f"/gpio/pin/{pin}", {"value": value})


@mcp.tool()
async def rem_get_gpio_pin(pin: int) -> dict[str, Any]:
    """
    Get GPIO pin state.
    
    Args:
        pin: GPIO pin number
    """
    return await api_request("GET", f"/gpio/pin/{pin}")


# ============================================================================
# I2C DEVICE TOOLS
# ============================================================================

@mcp.tool()
async def rem_get_i2c_devices() -> dict[str, Any]:
    """Get all configured I2C devices."""
    return await api_request("GET", "/i2c/devices")


@mcp.tool()
async def rem_get_i2c_device(device_id: str) -> dict[str, Any]:
    """
    Get I2C device status and values.
    
    Args:
        device_id: I2C device identifier
    """
    return await api_request("GET", f"/i2c/device/{device_id}")


@mcp.tool()
async def rem_set_i2c_relay(device_id: str, relay_num: int, value: bool) -> dict[str, Any]:
    """
    Control an I2C relay board relay.
    
    Args:
        device_id: I2C device identifier
        relay_num: Relay number (1-8 typically)
        value: True for ON, False for OFF
    """
    return await api_request("PUT", f"/i2c/device/{device_id}/relay/{relay_num}", {"value": value})


@mcp.tool()
async def rem_get_i2c_adc_value(device_id: str, channel: int) -> dict[str, Any]:
    """
    Read value from an I2C ADC channel.
    
    Args:
        device_id: I2C ADC device identifier
        channel: ADC channel number
    """
    return await api_request("GET", f"/i2c/device/{device_id}/adc/{channel}")


# ============================================================================
# SPI DEVICE TOOLS
# ============================================================================

@mcp.tool()
async def rem_get_spi_devices() -> dict[str, Any]:
    """Get all configured SPI devices."""
    return await api_request("GET", "/spi/devices")


@mcp.tool()
async def rem_get_spi_adc_value(device_id: str, channel: int) -> dict[str, Any]:
    """
    Read value from an SPI ADC channel (e.g., MCP3008).
    
    Args:
        device_id: SPI ADC device identifier
        channel: ADC channel number (0-7 for MCP3008)
    """
    return await api_request("GET", f"/spi/device/{device_id}/adc/{channel}")


# ============================================================================
# CONNECTION MANAGER TOOLS
# ============================================================================

@mcp.tool()
async def rem_get_connections() -> dict[str, Any]:
    """Get all configured connections between triggers and feeds."""
    return await api_request("GET", "/connections")


@mcp.tool()
async def rem_create_connection(trigger_id: str, feed_id: str, 
                                condition: str = "on_change") -> dict[str, Any]:
    """
    Create a connection between a trigger and a feed.
    
    Args:
        trigger_id: Source trigger identifier
        feed_id: Destination feed identifier
        condition: Trigger condition (on_change, on_high, on_low, etc.)
    """
    data = {
        "trigger": trigger_id,
        "feed": feed_id,
        "condition": condition
    }
    return await api_request("POST", "/connection", data)


@mcp.tool()
async def rem_delete_connection(connection_id: str) -> dict[str, Any]:
    """
    Delete a connection.
    
    Args:
        connection_id: Connection identifier
    """
    return await api_request("DELETE", f"/connection/{connection_id}")


# ============================================================================
# SYSTEM TOOLS
# ============================================================================

@mcp.tool()
async def rem_get_system_info() -> dict[str, Any]:
    """Get REM system information and status."""
    return await api_request("GET", "/system/info")


@mcp.tool()
async def rem_get_all_states() -> dict[str, Any]:
    """Get current state of all triggers and feeds."""
    return await api_request("GET", "/state/all")


def main():
    """Run the MCP server.

    Transport is selected via the MCP_TRANSPORT environment variable
    (default: stdio). When set to "sse", the server listens on MCP_HOST
    (default 0.0.0.0) and MCP_PORT (default 8005).
    """
    transport = os.getenv("MCP_TRANSPORT", "stdio")
    if transport == "sse":
        host = os.getenv("MCP_HOST", "0.0.0.0")
        port = int(os.getenv("MCP_PORT", "8005"))
        mcp.run(transport="sse", host=host, port=port)
    else:
        mcp.run()


if __name__ == "__main__":
    main()
