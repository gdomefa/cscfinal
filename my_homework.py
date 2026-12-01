#Solution Ver. of Foundations HW
import statistics

def weekly_temp(county, temp):
    """This function should use loops to display a chart of
    the temperatures in each of counties over the week """
    print("County Mon Tue Wed Thur Fri")
    
    for name in range(len(temp)): # each list in temp is a county
        print(county[name], end = " ")
        for num in range(len(temp[name])): # within each county, there are numbers for temperatures
            print(temp[name][num], end = " ")  # print each individual temperature in the counties       
        print()

def low_temp(county, day, temp):
    """This function should use loops to find which day of the week and county
    had the lowest temperature"""
    lowest = temp[0][0]
  for location in range(len(temp)):
        for date in range(len(temp[location])): # since its a nested loop, the first is the county and the second is the day
            if temp[location][date] < lowest:
                lowest = temp[location][date] # find lowest temperature
                name = county[location]
                week_day = day[location]
        
    return lowest, name, week_day
        

def city_avg():
    pass

def main():
    counties = ["Berkshire", "Franklin", "Hampden", "Hampshire"]
    temp = [[49, 37, 42, 49, 48], # Berkshire
            [58, 44, 46, 54, 55], # Franklin
            [56, 43, 45, 52, 53], # Hampden
            [56, 44, 45, 52, 52]] # Hampshire
    days = ["Mon.", "Tues.", "Wed.", "Thur.", "Fri."]
    #DO NOT MODIFY ABOVE THIS LINE:
    #_____________________________
    #weekly_temp(counties, temp)
    lowest_temp, lowest_county, day = low_temp(counties, days, temp)

if __name__ == "__main__":
    main()