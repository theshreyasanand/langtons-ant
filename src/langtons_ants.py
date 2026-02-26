#RUNNING THIS PROGRAM STARTS THE CV2 SIMULATION WINDOW
#SPACEBAR PAUSES THE ANT MOVEMENT
#[X] BUTTON AT THE TOP RIGHT CORNER CLOSES THE SIMULATION WINDOW

import cv2
import numpy as np
#I have used the cv2 library for this task.
#I chose this library only because I had some prior experience coding in Python using cv2.
#Although, during the task I realised that using Pygame would have been better, but I was almost done, so didn't switch.
#What I basically did was created a picture with a certain number of pixels(divisible by 100) and divided them into 100 small grids.
#For creating grids, I have clubbed (ONE_GRID)^2 no. of pixels as one grid.
#For the color of the grids, I have printed a square of the same size of the grid and the color of square is decided by the (B,G,R) value.
#(255,255,255) is considered white and (0,0,0) is considered black

DELAY=1 #This is the delay between each step in milliseconds, we can increase it if we want the ant to move slower.
ONE_GRID=7 #This is the number of pixels for each grid size, 7 is the most optimal value for my pc, but it may vary with other pcs.
#If the simulation environment becomes large such that the entire simulation environment isn't visible on the screen,
#We can consider decreasing the ONE_GRID size to 5. For Larger grid size, it can also be increased to 9.
#CONSTRAINT: The ONE_GRID value can only be an odd number so as to consider the central pixel coordinate as the grid coordinate.
#If it is set to an even number, there won't be any central pixel left in a grid.

GRD=(int)(ONE_GRID/2)
SIZE=(ONE_GRID*100+ONE_GRID*7,ONE_GRID*100)#This depicts the size of the Screen.
#I have reserved a certain part of the screen at the top for printing the STEP COUNTER
SIZE_SCREEN=(ONE_GRID*100+ONE_GRID*7,ONE_GRID*100,3)
pheromone=np.full(SIZE,0) #This is a matrix of the same size as the screen with the same coordinate system as the screen.
#This is used for the pheromone value. I initialise all of them to zero initially.
#If Ant 1 steps on it the pheromone value changes to 1 and to 2 for Ant 2
#A special pheromone value is considered when both the ants step on the same grid, a mixture of 2 and 1 considered as 3
pher_strength=np.full(SIZE,0.0) #This is also a matrix of the same dimensions used to store the pheromone strength which decays from 1 to 0 over 5 steps
screen=np.full(SIZE_SCREEN,(255,255,255),dtype=np.uint8)#This is the screen matrix.

#This is a function for the basic movement when an Ant steps on a White grid
def basicWhite(x1,y1,x0,y0):
    if(x1-x0>0 and y1-y0==0):
        y1+=ONE_GRID
    elif(x1-x0<0 and y1-y0==0):
        y1-=ONE_GRID
    elif(x1-x0==0 and y1-y0<0):
        x1+=ONE_GRID
    else:
        x1-=ONE_GRID
    return x1,y1

#This is a function for the basic movement when an Ant steps on a Black grid
def basicBlack(x1,y1,x0,y0):
    if(x1-x0>0 and y1-y0==0):
        y1-=ONE_GRID
    elif(x1-x0<0 and y1-y0==0):
        y1+=ONE_GRID
    elif(x1-x0==0 and y1-y0<0):
        x1-=ONE_GRID
    else:
        x1+=ONE_GRID
    return x1,y1

#This is a function for the special movement of Ant moving Ahead
def Ahead(x1,y1,x0,y0):
    if(x1-x0>0 and y1-y0==0):
        x1+=ONE_GRID
    elif(x1-x0<0 and y1-y0==0):
        x1-=ONE_GRID
    elif(x1-x0==0 and y1-y0<0):
        y1-=ONE_GRID
    else:
        y1+=ONE_GRID
    return x1,y1

#This is a line at the top of the screen above which the Step counter is printed   
cv2.line(screen,(0,ONE_GRID*7-1),(SIZE[1],ONE_GRID*7-1),(255,0,0),1)
#Randomly feeding the coordinates of the first Ant(x1,y1)
x1=GRD+np.random.randint(0,100)*ONE_GRID #Certain adjustments are made such that the coordinate of ant is always the central pixel coord of grid
y1=ONE_GRID*7+GRD+np.random.randint(0,100)*ONE_GRID
#(x0,y0) is the previous coordinate of Ant1 which determines the orientation of Ant. 
#Currently it is initialised such that the orientation of ant1 is heading upwards
x0,y0=x1,y1+ONE_GRID
#Randomly feeding the coordinates of the second Ant(x2,y2)
x3=GRD+np.random.randint(0,100)*ONE_GRID #Certain adjustments are made such that the coordinate of ant is always the central pixel coord of grid
y3=ONE_GRID*7+GRD+np.random.randint(0,100)*ONE_GRID
#(x2,y2) is the previous coordinate of Ant2 which determines the orientation of Ant. 
#Currently it is initialised such that the orientation of Ant2 is heading upwards
x2,y2=x3,y3+ONE_GRID

step=0 #This is the step counter
paused=False #A variable which turns true when spacebar is pressed, thus pausing the screen

while(True):
    if(not paused):
        #This block is executed only when the paused value if False
        text=f"STEP: {step}" #A string value for Step Counter
        #b,g,r and b2,g2,r2 are the variables used to extract the pixel intensities from the current coordinate of Ant1 and Ant2
        # (255,255,255):White and (0,0,0):Black
        b,g,r=screen[y1,x1] 
        b2,g2,r2=screen[y3,x3]

        #The coordinates of ants are stored in temporary variables as they will be used in pheromone updation and for correct orientation of ant
        tempx=x1
        tempy=y1
        tempx3=x3
        tempy3=y3

        #If both the ants are on the same grid, then we temporarily color the grid as Blue
        if(x1==x3 and y1==y3):
            cv2.rectangle(screen,(x1-GRD,y1-GRD),(x1+GRD,y1+GRD),(255,0,0),-1)
        #Else the grid is colored Red for Ant1 and Green for Ant2
        else:
            cv2.rectangle(screen,(x1-GRD,y1-GRD),(x1+GRD,y1+GRD),(0,0,255),-1)
            cv2.rectangle(screen,(x3-GRD,y3-GRD),(x3+GRD,y3+GRD),(0,255,0),-1) 
        cv2.putText(screen,text,(25,30),cv2.FONT_HERSHEY_SIMPLEX,1,(255,0,0),1) #Printing the Step Counter
        cv2.imshow("LANGTON'S ANTS",screen)
        cv2.putText(screen,text,(25,30),cv2.FONT_HERSHEY_SIMPLEX,1,(255,255,255),1)
        cv2.waitKey(DELAY)
        #Note that the Blue,Green and Red values are only temporary and after the ant moves from a grid, the color is changed to White or Black depending on the initial conditions
        if((b,g,r)==(255,255,255)):
            cv2.rectangle(screen,(x1-GRD,y1-GRD),(x1+GRD,y1+GRD),(0,0,0),-1)
        else:
            cv2.rectangle(screen,(x1-GRD,y1-GRD),(x1+GRD,y1+GRD),(255,255,255),-1)
        flag=1 #A flag variable indicating that a movement is taken
        if(pheromone[y1,x1]==1):
            #executed if the pheromone value is 1
            #I have applied the probability logic using the np.random.randint(1,101) function which returns a random value between 1 and 100
            #If it lies below the probability percentage, the Ahead() function is executed
            #80*strength of pheromne is the probability, strength is 1 initially and decreased with a step of 0.2
            if(np.random.randint(1,101)<=80*pher_strength[y1,x1]):
                x1,y1=Ahead(x1,y1,x0,y0)
                flag=0
        elif(pheromone[y1,x1]==2):
            #executed if the pheromone value is 2
            if(np.random.randint(1,101)<=20*pher_strength[y1,x1]):
                x1,y1=Ahead(x1,y1,x0,y0)
                flag=0
        elif(pheromone[y1,x1]==3):
            #executed if the pheromone value is 3
            #It is to be noted that this is a probability scenario which isn't given in the PS
            #Pheromone is initialised to 3 when both ants step on a certain grid together, thus leaving a mixture of pheromones
            #If an ant steps on the grid again before the influence of pheromone is dead, it is going to get confused
            #Both the pheromone recognition case can be applied in this case
            #So, the probability of moving ahead for own and cross pher recog is 0.8 and 0.2
            #I have considered that under this confusing scenario, the probability of moving ahead is the average of both the probabilities.
            #So, (0.8+0.2)/2 gives me 0.5 which is the net probability to move ahead for grids with pheromone=3
            if(np.random.randint(1,101)<=50*pher_strength[y1,x1]):
                x1,y1=Ahead(x1,y1,x0,y0)
                flag=0
        if(flag):
            #Executed if none of the Probability conditions meet and ant moves under basic movement conditions
            if((b,g,r)==(255,255,255)):
                x1,y1=basicWhite(x1,y1,x0,y0)
            else:
                x1,y1=basicBlack(x1,y1,x0,y0)
        
        #Similar Steps are taken for Ant 2 as well
        if((b2,g2,r2)==(255,255,255)):
            cv2.rectangle(screen,(x3-GRD,y3-GRD),(x3+GRD,y3+GRD),(0,0,0),-1)
        else:
            cv2.rectangle(screen,(x3-GRD,y3-GRD),(x3+GRD,y3+GRD),(255,255,255),-1)
        flag=1
        if(pheromone[y3,x3]==2):
            #executed if the pheromone value is 2
            if(np.random.randint(1,101)<=80*pher_strength[y3,x3]):
                x3,y3=Ahead(x3,y3,x2,y2)
                flag=0
        elif(pheromone[y3,x3]==1):
            #executed if the pheromone value is 1
            if(np.random.randint(1,101)<=20*pher_strength[y3,x3]):
                x3,y3=Ahead(x3,y3,x2,y2)
                flag=0
        elif(pheromone[y3,x3]==3):
            #executed if the pheromone value is 3
            if(np.random.randint(1,101)<=50*pher_strength[y1,x1]):
                x3,y3=Ahead(x3,y3,x2,y2)
                flag=0
        if(flag):
            if((b2,g2,r2)==(255,255,255)):
                x3,y3=basicWhite(x3,y3,x2,y2)
            else:
                x3,y3=basicBlack(x3,y3,x2,y2)
        
        #The following set of code is for the "Wrapping Up Effect" i.e. if the ant goes out of the screen,
        #The coordinate of ant's position is recalculated such that the Ant appears from the other part of screen.
        flagx0=flagy0=flagx2=flagy2=1 #These are flag variables which indicate that Wrapping Up effect happens or not
        #It should be noted that along with the current position of ant, the previous position of ant is also altered such that,
        #the orientation of ant isn't altered, If an ant is facing right at the right boundary, it still faces right after appearing from the left boundary
        if(x1>=SIZE[1]):
            x1=x1-SIZE[1]
            x0=0
            flagx0=0
        if(y1>=SIZE[0]):
            y1=y1-SIZE[1]
            y0=0
            flagy0=0
        if(x1<0):
            x1=SIZE[1]+x1
            x0=SIZE[1]-1
            flagx=0
        if(y1<ONE_GRID*7):
            y1=SIZE[1]+y1
            y0=SIZE[0]-1
            flagy0=0

        if(x3>=SIZE[1]):
            x3=x3-SIZE[1]
            x2=0
            flagx2=0
        if(y3>=SIZE[0]):
            y3=y3-SIZE[1]
            y2=0
            flagy2=0
        if(x3<0):
            x3=SIZE[1]+x3
            x2=SIZE[1]-1
            flagx2=0
        if(y3<ONE_GRID*7):
            y3=SIZE[1]+y3
            y2=SIZE[0]-1
            flagy2=0

        #DECAYING THE PREVIOUS STRENGTH VALUES OF PHEROMONES
        #Note that we haven't re-initialized the pheromone and strength values.
        #We will do it after decaying because we have assumed that the decay starts after the ant has moved one step.
        #I did it because if we decay it just after initialising it, the probability of moving ahead will never be 0.8,
        #It will always be 0.64 and we would not like that.
        #So the probability scenario looks like this, Ant1 deploys its pheromone and moves.
        #If Ant2 comes on the grid Ant1 just left, he will find a probability of 0.2(Cross pheromone recognition) of moving ahead 
        #which essentially means that the pheromone_strength is 1.0 and will decay under 5 another steps
        DECAY=1/5
        pher_strength[pheromone==1]-=DECAY
        pher_strength[pheromone==2]-=DECAY
        pher_strength[pher_strength<0]=0
        pheromone[pher_strength==0]=0 #This line was essentially not important/needed
        #This is because under my conditions, if pheromone_strength becomes 0, the ant will always follow the basic movement principle.
        #Even then, I have used this to avoid the execution delay due to the checking of probability(which always will be 0)
        
        #Now, we update the previous pheromone values of the previous grid of ant and also re-initialize the pher_strength to 1
        #It might look that it doesn't align with the logic given in the P.S.
        #But, that isn't the case. We certainly have changed the pheromone value after the movement of the ant, but
        #It should be noted it doesn't actually change the logic in P.S. because the pheromone value of any grid matters only when the next movement
        # of the ant is to be decided. Till now, there has been no movement apart from the ant dropping pheromone and going to next grid
        #The pheromone value isn't accounted during the movement of ant who dropped it.
        #Hence, it is entirely safe to initialise the pheromone values now.
        if(tempx==tempx3 and tempy==tempy3):
            pheromone[tempy,tempx]=3
            pher_strength[tempy,tempx]=1.0
        else:
            pheromone[tempy,tempx]=1
            pheromone[tempy3,tempx3]=2
            pher_strength[tempy,tempx]=1.0
            pher_strength[tempy3,tempx3]=1.0

        #We update the x0,y0,x2,y2 for correct orientation of ant    
        if(flagx0): x0=tempx
        if(flagy0):y0=tempy
        if(flagx2):x2=tempx3
        if(flagy2):y2=tempy3
        
        #Now we finally update the step indicating that all the conditions for one step has been met and executed correctly
        step+=1
    #The following lines are used to pause the screen using a space bar
    key=cv2.waitKey(DELAY) & 0xFF
    if(key==ord(' ')):
        paused=not paused #the paused boolean value is reversed whenever a spacebar is pressed
    #This line is used to terminate the loop once the [X] button at the top right bar is pressed
    if cv2.getWindowProperty("LANGTON'S ANTS", cv2.WND_PROP_VISIBLE) < 1:
        break
cv2.destroyAllWindows()