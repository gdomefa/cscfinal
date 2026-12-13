#Solution Ver. of Foundations HW
import statistics

def weekly_temp(county, temp):
    """This function should use loops to display a chart of
    the temperatures in each of counties over the week """
    print(f"County    Mon Tue Wed Thu Fri")
    
    for name in range(len(temp)): # each list in temp is a county
        print(f"{county[name]:10}", end = " ")
        for num in range(len(temp[name])): # within each county, there are numbers for temperatures
            print(temp[name][num], end = "  ")  # print each individual temperature in the counties       
        print()
# print at all, then get to print nicely aligned
def low_temp(county, day, temp):
    """This function should use loops to find which day of the week and county
    had the lowest temperature"""
    lowest = temp[0][0]
    for location in range(len(temp)):
        for date in range(len(temp[location])): # since its a nested loop, the first is the county and the second is the day
            if temp[location][date] < lowest:
                lowest = temp[location][date] # find lowest temperature
                name = county[location]
                week_day = day[date]
        
    return name, week_day, lowest
        

def avg(county, temp):
    """ Find the highest average temperature among the counties """
    average = statistics.mean(temp[0])
    highest = ""
    for location in range(len(temp)):
        if statistics.mean(temp[location]) > average: # checks if the current location has the highest average
            average = statistics.mean(temp[location]) 
            highest = county[location]
        #avg_temp = statistics.mean(temp[location]) (old method mentioned on Design)
        #average.append(avg_temp)
    return highest, average
    
  
def main():
    counties = ["Berkshire", "Franklin", "Hampden", "Hampshire"]
    temp = [[49, 37, 42, 49, 48], # Berkshire
            [58, 44, 46, 54, 55], # Franklin
            [56, 43, 45, 52, 53], # Hampden
            [56, 44, 45, 52, 52]] # Hampshire
    days = ["Mon.", "Tues.", "Wed.", "Thur.", "Fri."]

    #DO NOT MODIFY ABOVE THIS LINE:
    #_____________________________
    weekly_temp(counties, temp)
    print()
    lowest_county, day, lowest_temp = low_temp(counties, days, temp)
    print(f"{lowest_county} had the lowest temperature of {lowest_temp} degrees on {day}")
    high_county, highest_avg = avg(counties, temp)
    print(f"{high_county} had the highest average temperature of {highest_avg} degrees.")
    

if __name__ == "__main__":
    main()