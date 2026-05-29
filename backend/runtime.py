import os


def generate_runtime_files(schema):

    os.makedirs(
        "generated_app/frontend",
        exist_ok=True
    )

    os.makedirs(
        "generated_app/backend",
        exist_ok=True
    )

    os.makedirs(
        "generated_app/database",
        exist_ok=True
    )

    generated_files = []

    # =================================================
    # SQL GENERATION
    # =================================================

    sql_content = ""

    tables = schema[
        "database"
    ]["tables"]

    for table in tables:

        sql_content += f"""
CREATE TABLE {table} (
    id INT PRIMARY KEY
);

"""

    sql_path = (
        "generated_app/database/schema.sql"
    )

    with open(sql_path, "w") as f:

        f.write(sql_content)

    generated_files.append(sql_path)

    # =================================================
    # REACT APP GENERATION
    # =================================================

    pages = schema["pages"]

    page_components = ""

    for page in pages:

        page_components += f"""
<div
    style={{
        padding: "20px",
        marginBottom: "20px",
        background: "#1e293b",
        borderRadius: "16px"
    }}
>
    <h2>{page.title()} Page</h2>
</div>
"""

    react_content = f"""
export default function App() {{

    return (

        <div
            style={{
                background: "#020617",
                minHeight: "100vh",
                padding: "40px",
                color: "white",
                fontFamily: "sans-serif"
            }}
        >

            <h1>{schema["app_name"]}</h1>

            {page_components}

        </div>
    )
}}
"""

    react_path = (
        "generated_app/frontend/App.jsx"
    )

    with open(react_path, "w") as f:

        f.write(react_content)

    generated_files.append(react_path)

    # =================================================
    # FASTAPI ROUTES GENERATION
    # =================================================

    api_content = """
from fastapi import APIRouter

router = APIRouter()

"""

    for api in schema["apis"]:

        path = api["path"]

        method = api["method"].lower()

        route_name = (
            path.replace("/", "_")
            .replace("-", "_")
        )

        api_content += f"""

@router.{method}("{path}")
def {route_name}():

    return {{
        "endpoint": "{path}",
        "status": "working"
    }}

"""

    api_path = (
        "generated_app/backend/routes.py"
    )

    with open(api_path, "w") as f:

        f.write(api_content)

    generated_files.append(api_path)

    return {
        "status": "success",
        "generated_files": generated_files
    }