from django.shortcuts import render
from .forms import RouteForm,SearchForm
from .models import Airports,Routes
import math
# Create your views here.

#Add Routes
def add_routes(request):
    try:
        form = RouteForm()
        if request.method == 'POST':
            data = request.POST
            departure,is_created = Airports.objects.get_or_create(code=data.get('departure').upper())
            destination,is_created = Airports.objects.get_or_create(code=data.get('destination').upper())
            
            #Check route exists or not
            is_exists = Routes.objects.filter(departure = departure,position=data.get('position')).exists()
            if is_exists:
                return render(request,'addRoutes.html',context={'form':form,'error':'Route already exists.'})
            else: 
                # adding a route
                Routes.objects.create(
                    departure=departure,
                    destination=destination,
                    position = data.get('position'),
                    duration = data.get('duration')
                )
                
                return render(request,'addRoutes.html',context={'form':form,'message':'Route added successfully.'})

        return render(request,'addRoutes.html',context={'form':form})
    except Exception as e:
        print('Error occured in add_routes',e)

#Func to calculate longest distance
def calculate_longest_route(airport_id):
    try:
        routes = Routes.objects.filter(departure=airport_id)
    
        if not routes.exists():
            return 0, ''
        
        max_distance = 0
        position = ''
        
        for route in routes:
            dist, pos = calculate_longest_route(route.destination_id)
            dist += float(route.duration)
            if dist > max_distance:
                max_distance = dist
                position = route.position
        
        return max_distance, position
    except Exception as e:
        print('Error occured in calculate_longest_route',{e})

#Longest node
def longest_route(request):
    try:
        all_airports = Airports.objects.all()
        overall_max_distance = 0
        longest_path_position = ''

        for airport in all_airports:
            dist, pos = calculate_longest_route(airport.id)
            if dist > overall_max_distance:
                overall_max_distance = dist
                longest_path_position = pos
        print(overall_max_distance,longest_path_position)
        return render(request,'home.html',context={'distance':overall_max_distance,'position':longest_path_position})
    except Exception as e:
        print('Error occured in longest_route func',{e})        


#Func to calculate shortest distance
def calculate_shortest_route(airport_id):
    try:
        routes = Routes.objects.filter(departure=airport_id)
    
        if not routes.exists():
            return 0, ''
        
        #Initializing initially with infinity
        min_distance = math.inf
        position = ''
        
        for route in routes:
            resultDist, pos = calculate_shortest_route(route.destination_id)

            dist = float(route.duration)
            if dist + resultDist < min_distance:
                min_distance = dist + resultDist
                position = route.position
        
        return min_distance, position
    except Exception as e:
        print('Error occured in calculate_shortest_route func',{e})

#Shortest Node
def shortest_route(request):
    try:
        all_airports = Airports.objects.all()
        overall_min_distance = math.inf
        shortest_path_position = ''

        for airport in all_airports:
            dist, pos = calculate_shortest_route(airport.id)

            if dist == math.inf:
                return render(request,'home.html',context={'is_shortest':True})

            #To avoiding getting 0 from the base condition from recursive func
            if 0 < dist < overall_min_distance:
                overall_min_distance = dist
                shortest_path_position = pos
        print(overall_min_distance,shortest_path_position)
        return render(request,'home.html',context={'distance':overall_min_distance,'position':shortest_path_position,'is_shortest':True})
    except Exception as e:
        print('Error occured in shortest_route func',{e})

#Func to find Nth Child
def nth_route(airport_id,position):
    try:
        routes = Routes.objects.filter(departure=airport_id,position=position)
    
        if not routes.exists():
            return []
        
        nthAirport = []
        
        for route in routes:
            nth = nth_route(route.destination_id,position)
            nthAirport = [(route.destination.code,route.position)] + nth
        
        return nthAirport
    except Exception as e:
        print('Error occured in nth_route',{e})

#Search Nth Route
def find_nth_route(request):
    try:
        form = SearchForm()
        if request.method == 'POST':
            data = request.POST
            print(data)
            airport = Airports.objects.get(id=int(data.get('departure')))
            #Calling Recursive func return a list of tuple
            nthResultChild = nth_route(airport.id,position=data.get('position'))
            if nthResultChild == []:
                return render(request,'NthChildResult.html',context={'error':'No Nth Route Found'})
            else:
                # print(nthResultChild)
                return render(request,'NthChildResult.html',context={'data':{'child':nthResultChild[-1][0],'position':nthResultChild[-1][1]}})
        return render(request,'searchForm.html',context={'form':form})
    except Exception as e:
        print('Error occured in find_nth_route func',{e})