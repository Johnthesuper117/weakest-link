from flask import Flask, request

app = Flask(__name__)

# The Homepage
@app.route('/')
def home():
    return '''
    <h1>Welcome to Weakest Link</h1>
    <p>This is a training site for ethical hackers.</p>
    <a href="/search">Go to Vulnerable Search Page</a>
    '''

# The Vulnerable Page
@app.route('/search')
def search():
    # Get the 'query' parameter from the URL
    query = request.args.get('q', '')

    # VULNERABILITY:
    # We are injecting the user's input (query) directly into the HTML string
    # without any escaping or sanitization.
    page_content = f'''
    <h2>Search Results</h2>
    <p>You searched for: <b>{query}</b></p>
    <form action="/search" method="get">
        <input type="text" name="q" placeholder="Search here...">
        <input type="submit" value="Search">
    </form>
    '''
    
    return page_content

if __name__ == '__main__':
    # Debug mode helps during development but should be off in production
    # host='0.0.0.0' allows the container to accept connections from your computer
    app.run(debug=True, host='0.0.0.0', port=5000)