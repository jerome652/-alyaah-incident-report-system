def list_of_dictionary(reports_name, incident_Type,priority_level,description,current_status):
    if incident_Type not in ["lost id", "room issue","lab equipment damage","bullying "]:
        return"unsupported choices"
    if len(description) < 20:
        current_status = "Needs Revision"
    if  priority_level == "High":
        return "attached"
    if priority_level == "medium":
        return False
    if priority_level == "low":
        return False        
    if list_of_dictionary == True:
        return "on progress"
    else:
        return "not valid"
    


def Submit_report(reports_name, incident_Type,priority_level,description,current_status):    
    reports_name = input ("Enter a reporter name:")
    incident_type = input(" Enter incident type: lost id / room issue / lab equipment damage / bullying:" )
    priority_level = input(" Enter priority (low / medium / high):")
    description = input ( "Enter incident description:" )  
# while True:
print("1.Submit a new report ")
print("2.Review all submitted reports ")
print("3.Update report status ")
print("4.Count reports by status ")
print("5.Exit")
number_input = int(input("enter a number"))
   





