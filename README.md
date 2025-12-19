
# GoIP4 SMS Gateway

Home Assistant integration for GoIP GSM gateways (GST1610 firmware).

Repository: https://github.com/bezuglyy/goip4

## Features
- Send SMS via `goip4.send_sms`
- Config Flow setup
- HACS-ready

## Example
```yaml
action:
  service: goip4.send_sms
  data:
    line: 2
    phone: "79084596078"
    message: "Alarm triggered"
```
