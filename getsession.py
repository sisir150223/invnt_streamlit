"""
getsession.py — Snowflake Connection Factory

Provides two connection modes:
  1. SPCS (Snowpark Container Services): Reads OAuth token from /snowflake/session/token.
     With executeAsCaller: true in the service spec, all SQL executes as the actual
     logged-in user with their real role, making IS_ROLE_IN_SESSION() work correctly
     for the row access policy.
  2. Local Development: Reads credentials from config.config (INI file) or environment
     variables. Used for testing outside SPCS.

Exports:
  - connection()            -> snowflake.connector.SnowflakeConnection
  - create_session_object() -> snowflake.snowpark.Session
"""

import os
import snowflake.connector
from snowflake.snowpark import Session
import configparser

# Read local config file (only used when /snowflake/session/token does not exist)
parser = configparser.ConfigParser()
parser.read("./config.config")


def connection() -> snowflake.connector.SnowflakeConnection:
    """
    Create a Snowflake connection.

    In SPCS: Uses OAuth token from the container runtime. Environment variables
    (SNOWFLAKE_HOST, SNOWFLAKE_PORT, SNOWFLAKE_ACCOUNT, etc.) are auto-injected
    by the SPCS platform.

    Locally: Falls back to config.config INI file or environment variables for
    account, user, password, role, warehouse, database, schema.

    Returns:
        snowflake.connector.SnowflakeConnection: Active Snowflake connection.
    """
    if os.path.isfile("/snowflake/session/token"):
        creds = {
            'host': os.getenv('SNOWFLAKE_HOST'),
            'port': os.getenv('SNOWFLAKE_PORT'),
            'protocol': "https",
            'account': os.getenv('SNOWFLAKE_ACCOUNT'),
            'authenticator': "oauth",
            'token': open('/snowflake/session/token', 'r').read(),
            'warehouse': os.getenv('SNOWFLAKE_WAREHOUSE'),
            'database': os.getenv('SNOWFLAKE_DATABASE'),
            'schema': os.getenv('SNOWFLAKE_SCHEMA'),
        }
    else:
        creds = {
            'account': os.getenv('SNOWFLAKE_ACCOUNT') or parser.get("snowflake_connection", "account"),
            'user': os.getenv('SNOWFLAKE_USER') or parser.get("snowflake_connection", "username"),
            'password': os.getenv('SNOWFLAKE_PASSWORD') or parser.get("snowflake_connection", "password"),
            'role': os.getenv('SNOWFLAKE_ROLE') or parser.get("snowflake_connection", "role"),
            'warehouse': os.getenv('SNOWFLAKE_WAREHOUSE') or parser.get("snowflake_connection", "warehouse"),
            'database': os.getenv('SNOWFLAKE_DATABASE') or parser.get("snowflake_connection", "dbname"),
            'schema': os.getenv('SNOWFLAKE_SCHEMA') or parser.get("snowflake_connection", "schema"),
        }

    conn = snowflake.connector.connect(**creds)
    return conn


def create_session_object() -> Session:
    """
    Create a Snowpark Session using the active Snowflake connection.

    Wraps the raw connector connection in a Snowpark Session object,
    which provides DataFrame API access and SQL execution capabilities.

    Returns:
        snowflake.snowpark.Session: Active Snowpark session.
    """
    return Session.builder.configs({"connection": connection()}).create()

session = create_session_object()
print("Successfully created Snowpark Session")
print("Current user:", session.sql("SELECT CURRENT_USER()").collect()[0][0])

