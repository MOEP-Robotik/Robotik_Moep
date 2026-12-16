from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.robotics import DriveBase
from pybricks.parameters import Port, Direction

from bot import Bot 

bot = Bot()
bot.DB.settings(straight_speed=800)
bot.gyroturn(90, 0.5)
bot.gyroturn(-90, 0.5)