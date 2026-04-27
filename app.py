from flask import Flask, render_template, url_for, request, flash, redirect
from openai import OpenAI
import requests
import os


app = Flask(__name__)
app.secret_key = b'a secret key'

@app.route("/image_generator",methods=["GET"])
def index_get():
    return render_template("image_generator.html")

@app.route("/image_generator",methods=["POST"])
def image_generator():
    if(request.method=="POST"):
        img_path_list=[]
        num_of_images=request.form.get("number_of_images");
        for num in range(0,int(num_of_images)):
            global username
            Prompt=request.form["pmt"]
            api_key = open("API_KEY.txt", "r").read().strip()
            client=OpenAI(api_key=api_key)

            response = client.images.generate(
                model="dall-e-3",
                prompt=Prompt,
                n=1,
                size="1024x1024"
            )
            
            
            image_url = response.data[0].url  # Extract the image URL
            print("IMAGE URL=",image_url)

            image_path = f"static/images/Generated_Image{num+1}.png"  # Save in the static folder
            response = requests.get(image_url)
            img_path_list.append(image_path)
            
            if response.status_code == 200:
                with open(image_path, "wb") as file:
                    file.write(response.content)
                print(f"Image saved as {image_path}")
            else:
                print("Failed to download the image")
        print(img_path_list)
       
        return render_template("image_generator.html", img_path_list=img_path_list, prompt_value = Prompt)
   
    else:
        return render_template("image_generator.html")
       

if __name__ == "__main__":
    app.run(debug=True)


















