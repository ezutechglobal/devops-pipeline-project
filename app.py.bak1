from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <h1>Trinitech DevOps CI/CD Pipeline1</h1>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Linux useradd Command Tutorial</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            line-height: 1.6;
            margin: 40px;
            background-color: #f4f4f4;
            color: #333;
        }

        .container {
            max-width: 900px;
            margin: auto;
            background: white;
            padding: 30px;
            border-radius: 8px;
        }

        h1, h2 {
            color: #1d5c91;
        }

        code {
            background: #eee;
            padding: 3px 6px;
            border-radius: 4px;
        }

        pre {
            background: #222;
            color: #00ff99;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 15px;
        }

        th, td {
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }

        th {
            background: #1d5c91;
            color: white;
        }

        tr:nth-child(even) {
            background: #f2f2f2;
        }

        .note {
            background: #e8f4fd;
            padding: 15px;
            border-left: 5px solid #1d5c91;
            margin-top: 20px;
        }
    </style>
</head>

<body>

<div class="container">

    <h1>Linux useradd Command</h1>

    <p>
        <strong>useradd</strong> is a Linux command used to create
        a new user account on Linux servers such as CentOS,
        RHEL, and Ubuntu.
    </p>

    <h2>1. Basic Syntax</h2>

    <pre>sudo useradd username</pre>

    <p>Example:</p>

    <pre>sudo useradd devops</pre>

    <p>This creates a new Linux user called devops.</p>

    <h2>2. Create a User with a Home Directory</h2>

    <pre>sudo useradd -m devops</pre>

    <p>
        The <code>-m</code> option creates a home directory
        for the user.
    </p>

    <pre>/home/devops</pre>

    <h2>3. Set a Password</h2>

    <pre>sudo passwd devops</pre>

    <p>
        Linux will prompt you to enter and confirm
        the user's password.
    </p>

    <h2>4. Give the User Sudo Privileges (CentOS)</h2>

    <pre>sudo usermod -aG wheel devops</pre>

    <p>
        The <code>wheel</code> group grants sudo privileges
        on standard CentOS configurations.
    </p>

    <h2>5. Verify the User</h2>

    <pre>id devops</pre>

    <p>Alternatively, run:</p>

    <pre>grep devops /etc/passwd</pre>

    <h2>6. Other Useful Linux User Commands</h2>

    <table>
        <tr>
            <th>Command</th>
            <th>Purpose</th>
        </tr>
        <tr>
            <td>useradd -m devops</td>
            <td>Create a user with a home directory</td>
        </tr>
        <tr>
            <td>useradd -s /bin/bash devops</td>
            <td>Set Bash as the default shell</td>
        </tr>
        <tr>
            <td>useradd -M devops</td>
            <td>Create a user without a home directory</td>
        </tr>
        <tr>
            <td>useradd -G wheel devops</td>
            <td>Add a new user to the wheel group</td>
        </tr>
        <tr>
            <td>userdel devops</td>
            <td>Delete a user</td>
        </tr>
        <tr>
            <td>usermod -aG wheel devops</td>
            <td>Add an existing user to the wheel group</td>
        </tr>
        <tr>
            <td>groupadd developers</td>
            <td>Create a new group</td>
        </tr>
    </table>

    <h2>7. Practical DevOps Example</h2>

    <p>
        When setting up a CentOS server for a DevOps project,
        you can create a dedicated DevOps user.
    </p>

    <pre>
sudo useradd -m -s /bin/bash devops

sudo passwd devops

sudo usermod -aG wheel devops
    </pre>

    <p>Switch to the new user:</p>

    <pre>su - devops</pre>

    <div class="note">
        <strong>Important:</strong>
        Before granting sudo privileges, ensure the user
        is authorized to administer the server.
    </div>

    <h2>8. Summary</h2>

    <ul>
        <li><strong>useradd:</strong> Create a new user.</li>
        <li><strong>passwd:</strong> Set or change a password.</li>
        <li><strong>usermod:</strong> Modify an existing user.</li>
        <li><strong>userdel:</strong> Delete a user.</li>
        <li><strong>groupadd:</strong> Create a new group.</li>
    </ul>

    <p>
        These commands are fundamental to Linux system
        administration and DevOps engineering.
    </p>

</div>

</body>
</html>

    <p>Application Status: Running</p>
    <p>Version: 1.0</p>
    """


@app.route("/health")
def health():
    return jsonify(
        application="trinitech-devops-app",
        status="healthy",
        version="1.0"
    ), 200


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8080
    )
