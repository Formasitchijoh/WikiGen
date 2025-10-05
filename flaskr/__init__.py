import os

from flask import Flask


def create_app(test_config=None):
    # create and configure the app
    app = Flask(__name__, instance_relative_config=True) #creates the flask instance
    app.config.from_mapping(
        SECRET_KEY='dev',
        DATABASE=os.path.join(app.instance_path, 'flaskr.sqlite'),
    )

    if test_config is None:
        # load the instance config, if it exists, when not testing
        app.config.from_pyfile('config.py', silent=True)
    else:
        # load the test config if passed in
        app.config.from_mapping(test_config)

    # ensure the instance folder exists
    try:
        os.makedirs(app.instance_path)
    except OSError:
        pass
    
    @app.route('/hello')
    def hello():
        return "Hello world!"
    
    from . import db
    from . import auth
    from . import blog
    db.init_app(app)
    app.register_blueprint(auth.bp) #Importing and registering the auth blueprint into the factory of the flask aplication
    #Note blue prints are always imported into the factory where the flask application is created so that it has access to it
    app.register_blueprint(blog.bp)
    app.add_url_rule('/', endpoint='index') #Associate the endpoint name index with the / url so that url_for('index') or url_for('blog.index') will both work
    
    return app