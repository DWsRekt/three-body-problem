import numpy as np


class Body:
    def __init__(self, mass, pos, vel):
        type_checker(mass, ["mass",(int, float)])
        self.mass = mass
        type_checker(pos, ["pos",(np.ndarray)])
        self.pos = pos
        type_checker(vel, ["vel",()])
        self.vel = vel

def type_checker(parameter, types):
    if not isinstance(parameter, types[1]):
        raise TypeError(f"The parameter {types[0]} must be {types[1]}")



if __name__ == "__main__":
    body = Body(1, np.array([1,2,3]), 2)