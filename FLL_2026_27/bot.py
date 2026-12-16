"""Unser FLL Roboter (Saision 26/27)"""
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor
from pybricks.robotics import DriveBase
from pybricks.parameters import Port, Direction
from pybricks.tools import wait
from umath import sqrt

class Bot:
    """
    Hauptklasse für den Roborer mit allen Einstellungen, richtig toll! Sollte zur richtigen
    Verwendung für FLL instanziert werden.
    """

    DB: DriveBase
    kp: int = 2
    ki: int = 0.5
    kd: int = 40
    lasterror = 0
    integral = 0
    motors: dict[str, Motor]
    color_sensors = {
        "left": ColorSensor,
        "right": ColorSensor
    }
    HUB: PrimeHub

    def __init__(
            self,
            setting_param = [800, 300, 800, 300],
            gyro_use = False,
            kp: int = 2,
            ki: int = 0.4,
            kd: int = 40
            ):
        """
        Konstruktor für den Roboter. Tolle Digne müssen festgelegt werden:
        setting_param [straight_speed, straight_acceleration, turn_rate, turn_acceleration]
        gyro_use: Boolean
        kp, ki, kd als Parameter des PID für straights (und noch mehr)
        """
        self.HUB = PrimeHub()
        self.HUB.imu.reset_heading(0)

        self.kp = kp
        self.ki = ki
        self.kd = kd

        self.motors = {
            "left": Motor(Port.C, Direction.COUNTERCLOCKWISE),
            "right": Motor(Port.D),
            "front": Motor(Port.F),
            "back": Motor(Port.E)
        }
        self.DB = DriveBase(
            self.motors["left"],
            self.motors["right"],
            62.4,
            97
        )
        self.DB.use_gyro(gyro_use)
        self.DB.settings(straight_speed=setting_param[0],
                    straight_acceleration=setting_param[1],
                    turn_rate=setting_param[2],
                    turn_acceleration=setting_param[3])
        self.color_sensors = {
            "left": ColorSensor(port=Port.A),
            "right": ColorSensor(port=Port.B)
        }


    def __pid(
            self,
            messwert: float,
            sollwert: int,
            ):

        abweichung = 0
        error = sollwert - messwert
        p = error * self.kp
        abweichung = error - self.lasterror
        self.lasterror = error
        d = abweichung * self.kd
        self.integral = 0.5 * self.integral + error
        i = self.integral * self.ki
        return p+i+d
 
    def __f(self, s: int, ds: int, vmax: int, vmin: int, a: float) -> int:
        """
        returns the velocity, the bot should drive, perfoming an acceleration
        s: gesamt zu fahrende Strecke
        ds: bereits gefahrene Distanz
        vmax: maximale Geschwindigkeit
        vmin: minimale geschwindigkeit
        これってマジで最悪だ
        """
        if a * ds**2 + vmin >= vmax:
            if ds >= s - sqrt(abs((self.DB.state()[1]) / a)):
                return int(a * (ds - s)**2)
                
            else:
                return vmax
                
        else:
            return a * ds**2 + vmin
            

    def gyrostraight(self, distance: int, vmax: int = 750, vmin: int = 10, a: float = 0.5, sollwert: int = 0):
        """Drive the specified distance while correcting heading with the gyro."""
        if distance > 0:
            self.HUB.imu.reset_heading(0)
            self.DB.reset(0)
            while self.DB.distance() < distance :
                self.DB.drive(self.__f(distance, self.DB.distance(), vmax, vmin, a), self.__pid(self.HUB.imu.heading()-sollwert, 0))
            self.lasterror = 0
            self.DB.hold()
        else:
            self.DB.reset(0)
            self.HUB.imu.reset_heading(0)
            while self.DB.distance() > distance :
                self.DB.drive(-self.__f(abs(distance), abs(self.DB.distance()), vmax, vmin, a), self.__pid(self.HUB.imu.heading()-sollwert, 0))
            self.lasterror = 0
            self.DB.hold()
        self.gyroturn((self.HUB.imu.heading()-sollwert) * -1, 0.5)

    def gyroturn(self, winkel: int, verstaerkung: float):
        """Makes the robot perform a turn"""
        self.set_turn_acceleration(1000)
        self.HUB.imu.reset_heading(0)
        self.DB.reset(0)
        winkel = winkel - 2 if winkel > 0 else winkel + 2
        while abs(winkel-self.HUB.imu.heading())>2:
            speed = 100+abs(winkel-self.HUB.imu.heading())*verstaerkung
            self.DB.drive(0, winkel/abs(winkel)*speed)
        self.DB.hold()
        self.HUB.imu.reset_heading(0)
        self.DB.reset(0)
        #steht gerade oben in der Intialisierung (muss ich noch bearbeiten)

    def set_straight_speed(self, speed: int):
        """Sets straight speed"""
        self.DB.settings(straight_speed = speed)

    def set_straight_acceleration(self, accel: int):
        """Sets straight acceleration """
        self.DB.settings(straight_acceleration = accel)

    def set_turn_rate(self, rate: int):
        """Sets turn rate """
        self.DB.settings(turn_rate = rate)

    def set_turn_acceleration(self, accel: int):
        """Sets turn aceleration"""
        self.DB.settings(turn_acceleration = accel)

    def set_kp(self, kp: int = 2):#Vorwärts standard 2
        self.kp = kp

    def set_ki(self, ki: int = 0.4):#vorwärts standard 0.4
        self.ki = ki

    def set_kd(self, kd: int = 40):#vorwärts standard 40
        self.kd = kd

if __name__ == "__main__":
    #macht noch minimal fachsen
    bot = Bot()
    bot.set_kd()
    bot.set_kp(4)#standard rückwärts
    bot.set_ki(0.1)# .--.
    bot.gyrostraight(-2000, 700, vmin=20, a = 0.1)
