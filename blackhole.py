from math import sqrt
def blackhole_re():
    Mass = float(input("Enter the mass of the black hole in kg: "))
    if Mass <= 0:
        print("Mass must be a positive number.")
    else:
        
         #to find if the blackhole exists we must first find out
        G = 6.67430*10**-11
        c = 3*10**8
        schwartzchildR = (2*G*Mass)/(c**2)

        #escape velocity!!
        v = sqrt(2*Mass*G/schwartzchildR)
        #hawking radiation
        h = 1.054571817 * 10 **-34
        k_b = 1.380649 * 10 **-23
        pi = 3.141592653589793

        T = h * c**3/8*pi*G*Mass*k_b
        #Evaporation time.
        t = 5120*pi*G*Mass**3/h*c**4
        #time dilation.
        t8 = float(input("what is the time far from the blackhole IN hrs."))
        tf = t8*3600

        r = schwartzchildR +1000
        t0 = tf * sqrt(1-(2*G*Mass/r**2)) #at 1000km away is
        timeinabre = int(t0/3600)

        print(f"the radius of your blackhole is {schwartzchildR}\n and the Gravity experienced is {G}\n The radiation emmitedd is{T}\n the time it takes to radiate is{t} \n The time dilated from 1000km is {timeinabre}")

blackhole_re()