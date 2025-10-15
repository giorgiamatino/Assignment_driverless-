import numpy as np
import matplotlib.pyplot as plt

H = 24
K = 128
I = 7 #inner radius
O = 10 #outer radius

#calculation of polar coordinates (rs,thetas)
rs = [I+ i*(O-I)/(H-1) for i in range(H)]
thetas = [np.pi*i/(K-1) for i in range(K)]

#transition from polar to Cartesian coordinates
def pos_xy(r_idx, theta_idx):
    r = rs[r_idx]
    th = thetas[theta_idx]
    return (r*np.cos(th), r*np.sin(th))
 
#definition of euclidean distance
def euclidean_distance(A,B):
    return np.sqrt( (B[0]-A[0])**2 + (B[1]-A[1])**2 )

#starting and arrival point in polar coordinates
start = (H-1, 0)
stop = (H-1, K-1)
stop_xy = pos_xy(*stop) #arrival point in Cartesian coordinates

#definition a current state that initially coincides with start
current = start

#creation of a list "path" that will contain all the nodes that I'll touch (the first point will be the starting point)
path = [start]

#creation of a variable which will be increased whenever I'll move on a diffent point
tot_distance = 0.0

#creation of a loop that iterates until the point where I am coincides with the arrival point
while current!= stop: 
    r_idx, theta_idx = current
    #definition of nodes adjacent to a given node
    node = [
        #to move left or up I use -1
        #to move right or down I use +1
        (r_idx - 1, theta_idx - 1),(r_idx , theta_idx - 1),(r_idx + 1, theta_idx - 1), #nodes up
        (r_idx - 1, theta_idx),(r_idx + 1, theta_idx ), #nodes on the same plane
        (r_idx - 1, theta_idx + 1),(r_idx, theta_idx + 1),(r_idx + 1, theta_idx + 1) #nodes down
    ]

    #I only use the nodes that are inside the track
    valid_nodes = [(r, th) for (r,th) in node if 0<=r<H and 0<=th<K]

    #creation of a list to save distances
    distance = []

    #working only on the reachable nodes 
    for (r, th) in valid_nodes:
        #calculation of the distance between where I am and the adjacent point
        d_nodes = euclidean_distance(pos_xy(*current), pos_xy(r, th)) 
        #calculation of the distance between the adjacent point and the arrival point    
        d_final = euclidean_distance(pos_xy(r, th), pos_xy(*stop))
        distance.append(((r, th), d_nodes, d_final)) #starting to fill the list by putting the coordinates of the points and the calculated distances

    #Find the element in 'distance' with the minimum value d_final
    best = min(distance, key=lambda x:x[2])
    #the closest node will be the next node --> I save the coordinates
    next_node = best[0]
    #update the value of the distance travelled
    tot_distance += best[1]

    #update of the current node
    current = next_node
    path.append(current)

    #stopping the loop when the coordinates of the current node is equal to the arrival point
    if(current[0]==stop_xy[0] and current[1]==stop_xy[1]):
        break

print(f"Length of the path:{tot_distance:.4f}m") #output

#semicirconference plot
angles=np.linspace(0, np.pi, 500)
xI = I*np.cos(angles)
yI = I*np.sin(angles)
xO = O*np.cos(angles)
yO = O*np.sin(angles)
plt.plot(xI,yI, color='lightgray', linewidth=0.5)
plt.plot(xO,yO, color='lightgray', linewidth=0.5)

#segment plot 
plt.plot([-O, -I], [0,0], color='lightgray', linewidth=0.5)
plt.plot([O, I], [0,0], color='lightgray', linewidth=0.5)

#starting and arrival point plot
x_start, y_start = pos_xy(*start)
x_stop, y_stop = pos_xy(*stop)
plt.scatter(x_start, y_start, color='green')
plt.scatter(x_stop, y_stop, color='red')

#intermediate semicirconferences plot
for i in rs:
    x_int = i*np.cos(angles)
    y_int = i*np.sin(angles)
    plt.plot(x_int,y_int, color='lightgray', linewidth=0.5)

for i in thetas:
    x_ray = [I * np.cos(i), O * np.cos(i)]
    y_ray = [I * np.sin(i), O * np.sin(i)]
    plt.plot(x_ray, y_ray, color='lightgray', linewidth=0.5)

#path plot
x_path= [pos_xy(r, th)[0] for (r,th) in path]
y_path = [pos_xy(r, th)[1] for (r,th) in path]
plt.plot(x_path, y_path, linewidth=1.5, color='violet')

plt.title("Example of a path on a circular grid")
plt.axis('equal')
plt.show()