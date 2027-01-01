[Français](README.md) | **English**

# Connected box for the Renault Twizy

A small do-it-yourself box that plugs into the Twizy's diagnostic socket. It reads the state of the car and sends it to Home Assistant: battery level, voltage of the 14 cells, temperatures, health reported by the car, range, alerts. It also has its own web page, which works away from home.

Personal project, not affiliated with Renault. **The program, its web page and the names of the sensors are in French**: see the [list of names](#names-in-home-assistant).

<p align="center"><img src="images/page.png" alt="Page of the box: charge in progress, automatic stop, 12 V battery charge reading, and details of the 14 cells" width="700"></p>

*The page of the box. Battery values read on my own car, the others are examples.*

> ## 🛑 Liability
> **I built this box for my own vehicle, a 2018 Twizy 80, and it works for me. I own the car and its battery.** This does not mean it will work on yours. I share my work as is, for free, for those who are interested. It is not a product, a service or professional advice.
>
> **If you build, install or modify it, you do so entirely at your own risk.** I am not responsible for what you do with it, nor for the consequences, for example:
> - breakdown, fault or warning light, immobilised car, towing or repair costs;
> - damage to the car, the battery, the charger, the socket, the electrical installation or any other property;
> - accident, injury, short circuit or fire;
> - loss of warranty, insurance refusal or a problem at the vehicle inspection;
> - a mistake in this guide or in the program, a wrong value, a charge that does not stop.
>
> I promise neither that it will work for you, nor help, nor updates. **If you do not accept these conditions, do not use this project.**

> ## ⚠️ Read this before you start
> - **Tried on a single car: a 2018 Twizy 80.** Nothing guarantees that it works on a Twizy 45, another year or another battery.
> - **By default, the box only listens.** It sends nothing to the car.
> - **Sending commands is optional and at your own risk.** It may not work, cause a fault, interrupt a charge or immobilise the car.
> - You are working on the electronic network of a vehicle: check with your warranty and your insurance first.
> - **Rented battery?** It does not belong to you. Read your contract and ask the lessor for permission before plugging this box in, and above all before enabling commands.
> - If you are not comfortable with soldering and 12 V, get help.

## Previews

### On your phone, with or without Home Assistant
The page of the box follows the car live and switches to dark mode by itself, like the phone.

<p align="center"><img src="images/states.png" alt="Four previews of the page: on the road, charge limited to 900 W, charge stopped at 80% by the car, car warning in dark mode"></p>

### In Home Assistant
The box adds 70 sensors, settings and buttons, to use in your dashboards and automations. With the optional [EV charge tracker](https://github.com/JVmaisGpeur/ha-ev-charge-tracker) integration and a smart plug, you also see where the energy comes from and what each charge costs.

<p align="center"><img src="images/charging.png" alt="EV charge tracker card with the values of the box: mostly solar charge, battery at 74%, cost and savings" width="440"></p>

*Example situations, recreated with the real page and the real card. What was tried on the car is listed below.*

## What the box does

| Feature | Listen only | With commands |
|---|:---:|:---:|
| Battery level, voltage, current and power, health reported by the car | ✅ | ✅ |
| 14 cells and 7 module temperatures | ✅ | ✅ |
| Range, odometer, alerts, motor faults | ✅ | ✅ |
| Web page of the box, at home and on its own Wi-Fi | ✅ | ✅ |
| Stop the charge at a level, with a smart plug | ✅ cut while charging | ✅ **soft stop** |
| Stop of the charge **by the car**, even away from home | ❌ | ✅ |
| Charging power setting | ❌ | ✅ |
| 12 V battery charge reading | ❌ | ✅ |

**Why the stop is softer with commands:**
- **When only listening**, the smart plug cuts the current while the car is still charging, sometimes at full power. It works, but repeated cuts wear out the contacts of the plug.
- **With commands**, the car's charger stops first. The plug is cut afterwards, when it supplies almost nothing. If the car does not obey, the plug cuts anyway.

Listening is enough to track your charges and stop them at 80 % at home, with [EV charge tracker](https://github.com/JVmaisGpeur/ha-ev-charge-tracker) and a smart plug.

### What I tried on my car

| Feature | Result |
|---|---|
| Reading the battery, cells, temperatures and alerts | Works |
| Web page of the box, on the home Wi-Fi | Works |
| Stop of the charge by the car | Works |
| Charging power setting | Works. Lowest powers tried for less than a minute |
| 12 V battery charge reading, when turning the ignition off | Works, tried once. It shows the charging voltage, not that of the battery at rest. Not yet compared with a multimeter |
| 12 V battery charge reading, at the end of a car charge | Not obtained yet: the main battery probably falls asleep first |
| Automatic stop away from home | Not tried yet |
| Sleep over a long period | Not tried yet |
| Listening only | Works. Used for about a month without sending anything to the car, with the first versions of the program |
| Chip locked in listening mode (`LISTENONLY`, the original setting) | Works. Tried for about half an hour, during a charge |

## 1. Parts

| Part | Role | Caution |
|---|---|---|
| ESP32-C3 SuperMini | The brain, with Wi-Fi | 4 MB version |
| SN65HVD230 module | Connects the ESP32 to the car's network | **Remove its 120 Ω resistor** (often marked 121): the car's network already has its own |
| MP1584 step-down converter | Turns 12 V into 5 V | **Set it to 5.0 V before connecting the ESP32** |
| 1 A fuse and fuse holder | Protection | As close as possible to the plug, on the 12 V wire |
| Male OBD plug | Plugs into the car | The one from an old OBD reader will do |
| Multimeter, soldering iron | Setting and assembly | Essential |

## 2. Wiring

![Wiring diagram of the box](images/wiring.svg)

Trust the numbers on the **front face** of the OBD plug. Those moulded on the back may be reversed. Check every wire with a multimeter.

| OBD plug | Signal | Goes to |
|:---:|---|---|
| 16 | Permanent +12 V | 1 A fuse, then IN+ of the converter |
| 4 and 5 | Ground | IN− of the converter |
| 6 | CAN-H | CANH of the SN65HVD230 |
| 14 | CAN-L | CANL of the SN65HVD230 |

| From | To the ESP32-C3 |
|---|---|
| Converter OUT+ (5.0 V) | 5V |
| Converter OUT− | G |
| SN65HVD230 3V3 | 3.3 |
| SN65HVD230 GND | G |
| SN65HVD230 CTX | GPIO5 |
| SN65HVD230 CRX | GPIO4 |

**In this order:**
1. Power the converter alone and set its output to **5.0 V**.
2. Unplug it, then solder the ESP32 and the CAN module.
3. Check that there is no short circuit between +12 V, 5 V and ground.
4. Insulate everything. Nothing must be able to touch the car or get in the way of the pedals.

Never connect the ESP32 to USB and to the car at the same time.

## 3. Programming

**Connect the ESP32 alone to USB, never while it is on the car.**

You need Home Assistant with the **ESPHome Device Builder** app, version 2026.12 or later. The program was compiled with version 2026.12.3.

1. In ESPHome, open **Secrets** and add the lines of `secrets-exemple.yaml` with your own values.
2. Create a device and replace all its content with that of [`mon-boitier.yaml`](mon-boitier.yaml) ("my box"). It is the only file to copy. You may change the name of the hotspot in it; leave the rest as it is.
3. Click **Validate**. ESPHome then downloads the program and the page of the box. If there is an error, do not install.
4. First installation: ESP32 connected to the computer by **USB**, **not to the car**. The next ones go over Wi-Fi.
5. Home Assistant then offers to add the device: paste the same key as in the secrets.

The internet is only needed to build the program. The page is then stored in the box and works everywhere.

**Updating later:** turn on "Rester éveillé (maj)", ignition off and no charge in progress. In your file, change only the number on the `ref:` line, then install over Wi-Fi. Your settings and passwords stay in place. Nothing updates without you. The [changelog](CHANGELOG.md) tells what changes.

*Installation from a web page, without ESPHome, is being prepared.*

## 4. First test

Car stationary, **charging cable unplugged**, ignition off.

1. Plug the box into the diagnostic socket.
2. Turn the ignition on. No unusual warning light should appear on the dashboard.
3. In Home Assistant, "Bus CAN actif" turns on and the battery level arrives.
4. Compare with the dashboard: level, range, mileage.

**If a warning light appears or a value is absurd:** turn the ignition off, unplug the box and check the wiring. Do not drive with it.

Do not turn the ignition on during a charge: the car may report a fault. Unplug the cable first.

### 12 V battery and sleep
The diagnostic socket stays powered when the car is off, so the box always uses a little power. **With "Rester éveillé (maj)" on, it uses a little more of the 12 V battery.** Once the tests are done, turn **"Rester éveillé (maj)"** off: the box then falls asleep with the car and wakes up with it. Turn it back on before an update. If the car is not used for a long time, unplug the box.

### The 12 V battery charge reading
Its purpose is to check that the car properly recharges its small 12 V battery. It needs commands to be enabled (chapter 5). It is taken when the car finishes recharging this battery. It does **not** tell whether the battery is worn: for that, measure it with a multimeter after the car has rested for several hours.

"État du relevé de charge batterie 12 V", in Home Assistant, tells whether the last reading succeeded, and if not, why. After three failures in a row, readings stop: turn "Relevé de charge batterie 12 V automatique" off and on again to restart them.

An exact measurement, with the car at rest, needs different hardware. It is planned for a **version 2.0**, a different and more complete box. This one can be used as it is, nothing is missing.

## 5. Sending commands to the car (optional)

### What the box sends
- **Stop of the charge**: it copies a message from the battery and writes "stop charging" in it. 30 seconds at most.
- **Power limit**: it copies a message from the battery with a lower power, **never higher** than the one allowed.
- **12 V battery charge reading**: it asks the main battery one read question, once, at the end of a trip or a charge.

The stop and the limit are only sent during a charge, with the ignition off and the car stationary. The 12 V question is only asked with the cable unplugged and the car stationary. The box gives up if the car does not obey. It never writes to the motor controller and stores nothing in the car: once unplugged, everything is back to normal.

### What you accept by enabling it
- These features were only tried on **one 2018 Twizy 80**, over a short period.
- On another car, they may **not work** or **cause a fault**.
- A fault may interrupt the charge, turn on a warning light or prevent the car from starting.
- Never rely only on the box to stop a charge.
- If the battery is rented, do not enable commands without the lessor's permission.
- You alone are responsible for the consequences, as stated at the beginning of this guide.

### How to enable it
First use the box in listen-only mode for a few days, without any fault. Then, in your `mon-boitier.yaml` file:

```yaml
substitutions:
  mode_du_bus: NORMAL
  j_accepte_les_risques: "true"
```

`j_accepte_les_risques` means "I accept the risks". Install, then turn on **"Commandes à la voiture"**. If any one of these three steps is missing, nothing is sent.

For the 12 V battery charge reading, also turn on **"Relevé de charge batterie 12 V automatique"**: it is off at first.

### First stop test
1. **Stay next to the car**, ready to cut the plug.
2. Start a charge, ignition off, and wait one minute.
3. Press "Arrêter la charge".
4. The power must drop within a few seconds. If not, cut the plug.
5. Unplug the cable, turn the ignition on and check that no warning light is on.

### Back to listen-only
Turn "Commandes à la voiture" off: the effect is immediate. To make sure the chip itself can no longer send anything, put back `LISTENONLY` and `"false"`, then install again.

## 6. With EV charge tracker

In the settings of the integration, **Connected car** part, choose the sensors of the box.

These four settings are only useful **if commands are enabled**. When only listening, leave them empty:
- Charge stop by the car: "Arrêter la charge"
- Power limit of the car: "Puissance demandée"
- Stop level away from home: "Niveau d'arrêt de charge"
- Automatic stop by the car: "Arrêt automatique"

## 7. Away from home

Without a known Wi-Fi, the box creates its own after 2 to 3 minutes. Connect to it, then open `http://192.168.4.1` (the address is the same for every box). The phone may report "no internet access": stay connected.

The network is called **Boitier Twizy**, unless you changed its name, with the hotspot password chosen in the secrets. The page asks for the user `twizy` and the page password.

On a phone, you can add this page to the home screen.

## 8. Troubleshooting

| Problem | What to check |
|---|---|
| ESPHome does not download the program | Does Home Assistant have internet access? Does the number on the `ref:` line exist in the changelog? |
| No Wi-Fi | Network name and password, 2.4 GHz network |
| The computer does not find the board over USB | Is it a data cable? Hold the BOOT button while plugging the board in |
| "Bus CAN actif" stays off | Ignition on? CAN-H and CAN-L swapped? CTX and CRX swapped? |
| Warning light on the dashboard | Unplug the box; was the 120 Ω resistor really removed? |
| Update over Wi-Fi fails | Is the box asleep? Turn on "Rester éveillé (maj)" |
| Values do not move | The car is asleep: this is normal, the last value stays |
| "Écoute seule : envoi non activé dans le fichier" | Commands are not enabled in the file, see chapter 5 |

Did you try it on another Twizy? Tell me, even if it does not work: model, year and result. Do not publish any password, key or serial number.

## Names in Home Assistant

| Name | Meaning |
|---|---|
| Batterie, Énergie disponible, Autonomie | Battery level, available energy, range |
| Santé batterie (SOH) | Battery health, as reported by the car |
| Tension, Courant, Puissance batterie | Battery voltage, current, power |
| Tension cellule 01 to 14, Écart entre modules | Cell voltages, gap between the highest and the lowest |
| Température module 1 to 7, chargeur, moteur, contrôleur moteur | Temperatures: modules, charger, motor, motor controller |
| Compteur kilométrique, Vitesse, Sens de marche, Frein | Odometer, speed, direction, brake |
| Bus CAN actif, En charge | Car awake, charging |
| Alerte SERV / STOP / batterie 12 V / batterie de traction / température | Car alerts |
| Défaut moteur en cours, Dernier défaut moteur | Motor fault now, last motor fault |
| Dernier relevé de charge batterie 12 V, État du relevé de charge batterie 12 V | Last 12 V battery charge reading, result of the reading |
| Niveau d'arrêt de charge, Arrêt automatique | Stop level; automatic stop: Éteint (off), Loin de la maison (away from home), Toujours (always) |
| Puissance de charge maximale, Puissance demandée | Maximum charging power, requested power |
| Arrêter la charge, Commandes à la voiture | Stop the charge, allow commands to the car |
| Relevé de charge batterie 12 V automatique, Rester éveillé (maj) | Automatic 12 V battery charge reading, stay awake (for updates) |

## Licence and sources

Program, page and guide under the [MIT licence](LICENSE), without any warranty. Notices for other projects: [NOTICE.md](NOTICE.md).

The meaning of the car's messages comes from the work of the community, in particular [OVMS](https://github.com/openvehicles/Open-Vehicle-Monitoring-System-3), [Twizy_CAN](https://github.com/ianrmurphy/Twizy_CAN) and [Twizy-Virtual-BMS](https://github.com/dexterbg/Twizy-Virtual-BMS). The names of the motor faults are translated from OVMS and Twizy_CAN (MIT licence). The picture of the car was generated by AI.
