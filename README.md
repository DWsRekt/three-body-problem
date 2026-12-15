# three-body-problem

## Preparation
1. Initialize Objects with (mass, pos[x,y,z], velocity[v(x), v(y), v(z)])
2. Calculate the gravity between two bodies
3. Caculate the gravitational force for one body: J_i = SUM(J_ij) for i not j
4. Calculate the acceleration for each body by taking the gravitational force into consideration

Define a const Time

## Implement Euler
1. Calculate new velocity v_t by taking the current velocity v and the accerleration into consideration
2. Calculate new position r_t by taking the current position pos and the velocity into consideration

## Implement Verlet
tbd

## Implement Runge-Kutta

