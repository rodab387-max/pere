from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch


motorizquierdotracion = Motor(Port.D, Direction.CLOCKWISE)
motorDerechotracion = Motor(Port.E,Direction.COUNTERCLOCKWISE)

motorTraccion = Motor(Port.F, Direction.COUNTERCLOCKWISE)

pepe =DriveBase(motorizquierdotracion, motorDerechotracion,56, 114 )

pepe.use_gyro(True)

pepe.straight(100)
