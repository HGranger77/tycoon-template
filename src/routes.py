from flask import render_template, jsonify, make_response
from .cookies import load_resources_from_cookies, save_resources_to_cookie
from .clock import resources_lock


# ADD ROUTE TO SET COOKIES
# FIX ISSUE WERE REFRESHING PAGE CAUSES RESOURCES TO JUMP BACK TO 0

# SPLIT ROUTES INTO SEPARATE FILE FOR BETTER ORGANIZATION



def register_routes(app, basic_resources):
    """Register all game routes with the Flask app."""
    
    @app.route('/')
    @app.route('/index')
    def index():
        load_resources_from_cookies(basic_resources)
        with resources_lock:
            resources_snapshot = basic_resources.copy()
            for resource in resources_snapshot:
                resources_snapshot[resource] = f"{resources_snapshot[resource]:.2f}"
        response = make_response(render_template('index.html', title='Tycoon Game', basic_resources=resources_snapshot))
        return save_resources_to_cookie(response, basic_resources)

    @app.route('/api/increment-<resource>', methods=['POST'])
    def increment_resource(resource, increment=1):
        if resource not in basic_resources:
            return jsonify(success=False, error='Invalid resource'), 400
        with resources_lock:
            basic_resources[resource] += increment  # Button click gives 10x the idle rate
        response = make_response(jsonify(success=True))
        return save_resources_to_cookie(response, basic_resources)

    @app.route('/api/get-counts')
    def get_all_resource_counts():
        """Return formatted counts for all basic resources in one request."""
        with resources_lock:
            snapshot = {r: f"{basic_resources[r]:.2f}" for r in basic_resources}
        response = make_response(jsonify(snapshot))
        return save_resources_to_cookie(response, basic_resources)
    
    # @app.route('/api/get-<resource>-count')
    # def get_resource_count(resource):
    #     # maintain backwards compatibility for single-resource calls
    #     if resource not in basic_resources:
    #         return jsonify(error='Invalid resource'), 400
    #     with resources_lock:
    #         count = f"{basic_resources[resource]:.2f}"
    #     response = make_response(jsonify(**{resource: count}))
    #     return save_resources_to_cookie(response, basic_resources)
