import requests


# Fetch a post from a public API
def fetch_data():
    response = requests.get(
    "https://jsonplaceholder.typicode.com/posts/1",
    timeout=10
)

    if response.status_code == 200:
        return response.json()

    return {}


# Display the fetched post
if __name__ == "__main__":
    post = fetch_data()

    if post:
        print("Fetched Post Title:", post.get("title", "No title found"))

        with open("post_data.txt", "w") as file:
            file.write(str(post))

        print("Post data saved to post_data.txt")