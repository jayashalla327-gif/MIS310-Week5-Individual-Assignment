#Collect the Registration Information

name= input("Enter the Participant name: ")
ParticipantType= input("s for student, e for employee, or g for guest:")
RegistrationDay = int(input('Enter registers  days (1-7:) '))
WorkshopSelection=input("Attend the optional workshop (y/n)? ")
EveningSession =  input("Attend the evening session (y/n)? ")

#Determine the Base Registration Fee
if ParticipantType == "s":
    participantTypename = 'students'
    BaseFee = 45.00

elif ParticipantType == "e":
    participantTypename = 'employees'
    BaseFee = 70.00

else:
    participantTypename = 'guests'
    BaseFee = 95.00

#Determine the Early-Registration Discount
if participantTypename == 's' and  (RegistrationDay == 1 or RegistrationDay == 2):
    discount = BaseFee * 0.20
elif participantTypename == 'e' and (RegistrationDay == 1 or RegistrationDay == 2 or RegistrationDay == 3):
    discount = BaseFee * 0.10

else:
    discount = BaseFee * 0.0

#Determine the Workshop Fee

if WorkshopSelection == 'y':
    workshopFee = 30.00
else:
    workshopFee = 0.00

#Determine the Evening Parking Fee
if EveningSession == "y":

    if WorkshopSelection == "y" and (ParticipantType == "s" or ParticipantType == "e"):
        parkingFee = 0.00
    else:
        parkingFee = 12.00
else:
    parkingFee = 0.00


#Calculate the final cost
finalCost = BaseFee - discount + workshopFee + parkingFee



#Determine the Registration Category
if finalCost <= 60.00:
    registrationCategory = 'Budget Registration'
elif finalCost <= 100.00:
    registrationCategory = ' Standard Registration'
else:
    registrationCategory = ' Premium Registration'


print("Participant", name)
print("Participant type", participantTypename)
print("Base registration fee$", format (BaseFee, ".2f"))
print(" Early-registration discount$", format (discount, ".2f"))
print("Workshop fee$", format (workshopFee, ".2f"))
print("Evening parking fee", format (parkingFee, ".2f"))
print("Final registration cost", format (finalCost, ".2f"))
print("Registration category:", registrationCategory)









