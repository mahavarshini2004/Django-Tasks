
<!DOCTYPE html>
<html>
<head>
    <title>Employee Details</title>
</head>
<body style="font-family: Arial; background-color: #f2f2f2;">

    <h1 style="text-align:center; color: navy;">
        Employee Details
    </h1>

    <div style="width:400px; margin:auto;
                background:white; padding:25px;
                border-radius:10px;">

        <h2>{{ employee.name }}</h2>

        <p><b>Employee ID:</b> {{ employee.id }}</p>
        <p><b>Email:</b> {{ employee.email }}</p>
        <p><b>Department:</b> {{ employee.department }}</p>
        <p><b>Designation:</b> {{ employee.designation }}</p>
        <p><b>Salary:</b> {{ employee.salary }}</p>

        <a href="{% url 'employee_list' %}">
            Back to Employee List
        </a>

    </div>

</body>
</html>
