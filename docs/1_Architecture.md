# WiFi Access Point binding

## Architecture

The WiFi Access Point binding is based on the [legato.io](https://legato.io/) WiFi API.

This binding uses `hostapd` for launching the WiFi Access Point and `dnsmasq` for managing the IP addresses (DHCP).

It exposes a standard set of REST/Websocket APIs, providing a simple yet powerful mechanism to configure and control a WiFi Access Point dynamically. It's possible to manage network parameters such as:

* Interface name
* Domain name
* Hostname
* SSID and passphrase (or pre-shared key)
* Country code
* Security protocol
* Access Point IP address and DHCP range (start, stop, netmask)
* WiFi discoverability
* Maximum number of clients
* IEEE standard mask
* Channel number used by the Access Point

These parameters are configured via JSON files or runtime API commands.

* Define a config.json with 'script' for Access Point parameters.
* Use standard `afb-devtools-ui` or provide a custom HTML5 page.

The binding sends status and event updates asynchronously through websocket events (you can subscribe to these events to see the Access Point status, the client connection or disconnection...).

## Documentation

* [Installation steps]({% chapter_link wifiap-binding.installation %})
* [Usage guide]({% chapter_link wifiap-binding.usage-guide %})

## HTML5 test page

![wifiap-binding-html5](./assets/wifiap-binding-devtools.png)