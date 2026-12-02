
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.robotics import DriveBase
from pybricks.parameters import Port, Direction
from pybricks.tools import wait, StopWatch
from pybricks.parameters import Button
from bot import Bot 

bot = Bot()

bot.DB.settings(straight_acceleration=1000)
bot.DB.settings(straight_speed=300)

bot.gyrostraight(720)
bot.DB.arc(-85, 95)
wait(1000)
bot.gyrostraight(-10)
bot.gyroturn(20, 0.5)
bot.gyrostraight(-50)
bot.gyroturn(30, 0.5)
bot.gyrostraight(-720)
#bot.gyrostraight(400)
#bot.DB.arc(-20, 75)
#bot.gyrostraight(25)
#bot.gyroturn(-20, 0.5)
#bot.gyrostraight(-767)
