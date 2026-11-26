""" plt.plot(trayectory_data["t"], residuals)
plt.axhline(0, color="gray", ls="--")
plt.xlabel("t(s)")
plt.ylabel("Residual [N m]")
r 1 blue
r2 orange
contact gray column histogram
step t 2.5 [0, 20], step res 2 [-4, 6]
plt.show() """

""" plt.plot(trayectory_data["t"], residuals)
plt.axhline(0, color="gray", ls="--")
plt.xlabel("t(s)")
plt.ylabel("q1 [rad]")
q1 reference --
q1 measured blue
link1 link 2 link 2 gray column histogram
lack line at 0.0
step t 2.5 [0, 20], step res 2 [-0.1, 0.3]
plt.show() """

""" plt.plot(trayectory_data["t"], residuals)
plt.axhline(0, color="gray", ls="--")
plt.xlabel("t(s)")
plt.ylabel("q2 [rad]")
q2 reference --
q2 measured orange
link1 link 2 link 2 gray column histogram
lack line at 0.0
step t 2.5 [0, 20], step 2 [-2, 0.5]
plt.show() """

""" plt.plot(trayectory_data["t"], residuals)
plt.axhline(0, color="gray", ls="--")
plt.xlabel("t(s)")
plt.ylabel("[N m]")
mean20 |r1| blue
mean20 |r2| orange
contact gray column histogram
step t 2.5 [0, 20], step 1 [0, 6]
plt.show() """

""" plt.plot(trayectory_data["t"], residuals)
plt.axhline(0, color="gray", ls="--")
plt.xlabel("t(s)")
plt.ylabel("[N m]")
|r1 - trend| blue
|r2 - trend| orange
contact gray column histogram
step t 2.5 [0, 20], step 1 [0, 6]
plt.show() """

""" plt.plot(trayectory_data["t"], residuals)
plt.axhline(0, color="gray", ls="--")
plt.xlabel("t(s)")
plt.ylabel("[N m]")
|r1 - trend| blue
|r2 - trend| orange
contact gray column histogram
step t 2.5 [0, 20], step 1 [0, 6]
plt.show() """

""" plt.plot(trayectory_data["t"], residuals)
plt.axhline(0, color="gray", ls="--")
plt.xlabel("t(s)")
plt.ylabel("q2 [rad]")
r1 qd1 blue
r2 qd2 orange
link1 link 2 link 2 contact gray column histogram
black line at 0.0
step t 2.5 [0, 20], step 0.5 [-2, 1]
plt.show() """

""" plt.plot(trayectory_data["t"], residuals)
plt.axhline(0, color="gray", ls="--")
plt.xlabel("t(s)")
plt.ylabel("P(Y = 1 | X)")
P(Y = 1 | X) black
p* = 0.5 red --
p* = 0.986 green --
link1 link 2 link 2 contact gray column histogram
black line at 0.0
step t 2.5 [0, 20], step 0.2 [0, 1]
plt.show() """