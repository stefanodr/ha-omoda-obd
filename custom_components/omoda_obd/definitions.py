"""Sensors sent by the Omoda OBD app. Keys are OBD PIDs (hex) or app-computed values."""

from dataclasses import dataclass

from homeassistant.components.sensor import SensorDeviceClass

# Replaced at runtime by the currency configured in Home Assistant.
CURRENCY = "CURRENCY"


@dataclass(frozen=True)
class Definition:
    """Metadata of one value."""

    name: str
    unit: str | None
    device_class: SensorDeviceClass | None
    precision: int


SENSORS: dict[str, Definition] = {
    "d": Definition("Speed (OBD)", "km/h", SensorDeviceClass.SPEED, 0),
    "c": Definition("Engine RPM", "rpm", None, 0),
    "4": Definition("Engine Load", "%", None, 1),
    "b": Definition("Intake Manifold Pressure", "kPa", SensorDeviceClass.PRESSURE, 0),
    "5": Definition("Engine Coolant Temperature", "°C", SensorDeviceClass.TEMPERATURE, 1),
    "f": Definition("Intake Air Temperature", "°C", SensorDeviceClass.TEMPERATURE, 1),
    "2f": Definition("Fuel Level (From Engine ECU)", "%", None, 1),
    "5b": Definition("Hybrid Battery Charge (%)", "%", SensorDeviceClass.BATTERY, 1),
    "42": Definition("Voltage (Control Module)", "V", SensorDeviceClass.VOLTAGE, 2),
    "23": Definition("Fuel Rail Pressure", "kPa", SensorDeviceClass.PRESSURE, 0),
    "a": Definition("Fuel pressure", "kPa", SensorDeviceClass.PRESSURE, 0),
    "33": Definition("Barometric pressure (from vehicle)", "kPa", SensorDeviceClass.PRESSURE, 0),
    "47": Definition("Absolute Throttle Position B", "%", None, 1),
    "46": Definition("Ambient air temp", "°C", SensorDeviceClass.TEMPERATURE, 1),
    "9a": Definition("ECU(7ED): Hybrid/EV System Battery Voltage", "V", SensorDeviceClass.VOLTAGE, 2),
    "1a6": Definition("Odo meter Omoda", "km", SensorDeviceClass.DISTANCE, 1),
    "e": Definition("Timing Advance", "°", None, 0),
    "11": Definition("Throttle Position(Manifold)", "%", None, 1),
    "15": Definition("O2 Bank 1 Sensor 2 Voltage", "V", SensorDeviceClass.VOLTAGE, 3),
    "1f": Definition("Run time since engine start", "s", SensorDeviceClass.DURATION, 0),
    "21": Definition("Distance travelled with MIL/CEL lit", "km", SensorDeviceClass.DISTANCE, 1),
    "2c": Definition("EGR Commanded", "%", None, 1),
    "2d": Definition("EGR Error", "%", None, 1),
    "31": Definition("Distance travelled since codes cleared", "km", SensorDeviceClass.DISTANCE, 1),
    "32": Definition("Evap System Vapour Pressure", "Pa", SensorDeviceClass.PRESSURE, 0),
    "34": Definition("O2 Bank 1 Sensor 1 Wide Range Equivalence Ratio", "λ", None, 3),
    "3c": Definition("Catalyst Temperature (Bank 1,Sensor 1)", "°C", SensorDeviceClass.TEMPERATURE, 1),
    "43": Definition("Engine Load(Absolute)", "%", None, 1),
    "44": Definition("Commanded Equivalence Ratio(lambda)", None, None, 3),
    "45": Definition("Relative Throttle Position", "%", None, 1),
    "49": Definition("Accelerator PedalPosition D", "%", None, 1),
    "5e": Definition("Fuel Rate (direct from ECU)", "L/m", None, 3),
    "ff1001": Definition("Speed (GPS)", "km/h", SensorDeviceClass.SPEED, 0),
    "ff1006": Definition("GPS Latitude", "°", None, 6),
    "ff1005": Definition("GPS Longitude", "°", None, 6),
    "ff1010": Definition("GPS Altitude", "m", SensorDeviceClass.DISTANCE, 0),
    "ff1202": Definition("Turbo Boost & Vacuum Gauge", "psi", SensorDeviceClass.PRESSURE, 2),
    "ff1204": Definition("Trip Distance", "km", SensorDeviceClass.DISTANCE, 1),
    "ff1208": Definition("Trip average Litres/100 KM", "l/100km", None, 1),
    "ff1225": Definition("Torque", "ft-lb", None, 0),
    "ff1238": Definition("Voltage (OBD Adapter)", "V", SensorDeviceClass.VOLTAGE, 2),
    "ff125c": Definition("Fuel cost (trip)", CURRENCY, None, 2),
    "ff1271": Definition("Fuel used (trip)", "l", None, 3),
    "ff1239": Definition("GPS Accuracy", "m", SensorDeviceClass.DISTANCE, 0),
    "ff123b": Definition("GPS Bearing", "°", None, 0),
    "ff1237": Definition("GPS vs OBD Speed difference", "km/h", SensorDeviceClass.SPEED, 0),
    "ff1220": Definition("Acceleration Sensor(X axis)", "g", None, 2),
    "ff1221": Definition("Acceleration Sensor(Y axis)", "g", None, 2),
    "ff1222": Definition("Acceleration Sensor(Z axis)", "g", None, 2),
    "ff1223": Definition("Acceleration Sensor(Total)", "g", None, 2),
    "ff1270": Definition("Barometer (on Android device)", "mbar", SensorDeviceClass.ATMOSPHERIC_PRESSURE, 0),
    "ff1203": Definition("Kilometers Per Litre(Instant)", "kpl", None, 1),
    "ff1207": Definition("Litres Per 100 Kilometer(Instant)", "l/100km", None, 1),
    "ff1201": Definition("Miles Per Gallon(Instant)", "mpg", None, 1),
    "ff1206": Definition("Trip average KPL", "kpl", None, 1),
    "ff1205": Definition("Trip average MPG", "mpg", None, 1),
    "ff5202": Definition("Kilometers Per Litre(Long Term Average)", "kpl", None, 1),
    "ff5203": Definition("Litres Per 100 Kilometer(Long Term Average)", "l/100km", None, 1),
    "ff1257": Definition("CO₂ in g/km (Instantaneous)", "g/km", None, 0),
    "ff1258": Definition("CO₂ in g/km (Average)", "g/km", None, 0),
    "ff125a": Definition("Fuel flow rate/minute", "cc/min", None, 0),
    "ff1249": Definition("Air Fuel Ratio(Measured)", ":1", None, 2),
    "ff124d": Definition("Air Fuel Ratio(Commanded)", ":1", None, 2),
    "ff126a": Definition("Distance to empty (Estimated)", "km", SensorDeviceClass.DISTANCE, 1),
    "ff1263": Definition("Average trip speed(whilst moving only)", "km/h", SensorDeviceClass.SPEED, 0),
    "ff1272": Definition("Average trip speed(whilst stopped or moving)", "km/h", SensorDeviceClass.SPEED, 0),
    "ff1266": Definition("Trip Time(Since journey start)", "s", SensorDeviceClass.DURATION, 0),
    "ff1267": Definition("Trip Time(whilst stationary)", "s", SensorDeviceClass.DURATION, 0),
    "ff1268": Definition("Trip Time(whilst moving)", "s", SensorDeviceClass.DURATION, 0),
    "ff1296": Definition("Percentage of City driving", "%", None, 1),
    "ff1297": Definition("Percentage of Highway driving", "%", None, 1),
    "ff1298": Definition("Percentage of Idle driving", "%", None, 1),
}
