from bs4 import BeautifulSoup

def modify_service_code(file_path):
    # Open the file and read its content
    with open(file_path, 'r') as file:
        content = file.read()

    # Parse the HTML content using BeautifulSoup
    soup = BeautifulSoup(content, 'html.parser')

    # Find all the service boxes
    service_boxes = soup.find_all('div', class_='col-lg-4 col-md-6')

    # Loop through each service box and make the required modifications
    for service_box in service_boxes:
        # Find the service icon and thum image
        service_icon = service_box.find('div', class_='service-icon').find('img')
        service_thum = service_box.find('div', class_='service-thum').find('img')
        
        if service_icon and service_thum:
            # Replace the service-icon image src with the fixed image
            service_icon['src'] = 'assets/images/home-1/brand-shape.png'
            
            # Replace the service-thum image src with the original service-icon image src
            service_thum['src'] = service_icon['src']
    
    # Write the modified content back into the file
    with open(file_path, 'w') as file:
        file.write(str(soup))

    print(f"File '{file_path}' has been modified successfully.")

# Example usage: modify_service_code('demo.txt')


modify_service_code('demo.txt')
