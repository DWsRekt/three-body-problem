import numpy as np

def gravity_between_two_bodies(m1, m2, r1, r2):
    """
    Calculate the gravitational force between two bodies.

    Parameters:
    m1 (float): Mass of the first body in kilograms.
    m2 (float): Mass of the second body in kilograms.
    r1 (numpy.ndarray): Position vector of the first body in meters.
    r2 (numpy.ndarray): Position vector of the second body in meters.

    Returns:
    numpy.ndarray: Gravitational force vector between the two bodies in newtons.
    """
    G = 6.67430e-11  # Gravitational constant in m^3 kg^-1 s^-2
    r = r2 - r1
    distance = np.linalg.norm(r)

    if distance == 0:
        raise ValueError("The two bodies cannot occupy the same position in space.")

    force_magnitude = G * (m1 * m2) / (distance ** 2)  # Magnitude
    force_vector = force_magnitude * (r / distance)  # Directional force vector

    return force_vector

def gravity_for_one_body(body, other_bodies):
    """
    Calculate the total gravitational force acting on a body due to other bodies.

    Parameters:
    body (Body): Body to calculate the gravitational force for.
    other_bodies (list of Body): List of other bodies in the system.

    Returns:
    numpy.ndarray: Gravitational force vector acting on one body.
    """
    total_force = np.zeros(3)

    for other in other_bodies:
        if body is not other:
            force = gravity_between_two_bodies(body.mass, other.mass, body.pos, other.pos)
            total_force += force

    return total_force

def acceleration_due_to_gravity(body, other_bodies):
    """
    Calculate the acceleration of a body due to gravitational forces from other bodies.

    Parameters:
    body (Body): The body for which to calculate the acceleration.
    other_bodies (list of Body): List of other bodies exerting gravitational force.

    Returns:
    numpy.ndarray: Acceleration vector of the body due to gravity.
    """
    acceleration = np.zeros(3)
    total_force = gravity_for_one_body(body, other_bodies)
    acceleration = total_force / body.mass
    return acceleration