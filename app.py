from flask import Flask, Response, request
import xml.etree.ElementTree as ET

app = Flask(__name__)

XML_FILE = "employees.xml"


@app.route("/")
def home():
    return "REST API with XML is running"


# READ
@app.route("/employees", methods=["GET"])
def get_employees():

    tree = ET.parse(XML_FILE)
    root = tree.getroot()

    xml_data = ET.tostring(root, encoding="unicode")

    return Response(xml_data, mimetype="application/xml")


# CREATE
@app.route("/employees", methods=["POST"])
def add_employee():

    try:

        xml_data = request.data.decode("utf-8")
        employee_xml = ET.fromstring(xml_data)

        emp_id = employee_xml.find("id").text
        name = employee_xml.find("name").text
        department = employee_xml.find("department").text

        tree = ET.parse(XML_FILE)
        root = tree.getroot()

        employee = ET.SubElement(root, "employee")

        ET.SubElement(employee, "id").text = emp_id
        ET.SubElement(employee, "name").text = name
        ET.SubElement(employee, "department").text = department

        tree.write(XML_FILE)

        return Response(
            "<message>Employee Added Successfully</message>",
            mimetype="application/xml",
            status=201
        )

    except Exception as e:

        return Response(
            f"<error>{str(e)}</error>",
            mimetype="application/xml",
            status=400
        )


# UPDATE
@app.route("/employees/<id>", methods=["PUT"])
def update_employee(id):

    try:

        xml_data = request.data.decode("utf-8")
        updated_data = ET.fromstring(xml_data)

        tree = ET.parse(XML_FILE)
        root = tree.getroot()

        for emp in root.findall("employee"):

            if emp.find("id").text == id:

                emp.find("name").text = updated_data.find("name").text
                emp.find("department").text = updated_data.find("department").text

                tree.write(XML_FILE)

                return Response(
                    "<message>Employee Updated Successfully</message>",
                    mimetype="application/xml"
                )

        return Response(
            "<message>Employee Not Found</message>",
            mimetype="application/xml",
            status=404
        )

    except Exception as e:

        return Response(
            f"<error>{str(e)}</error>",
            mimetype="application/xml",
            status=400
        )


# DELETE
@app.route("/employees/<id>", methods=["DELETE"])
def delete_employee(id):

    tree = ET.parse(XML_FILE)
    root = tree.getroot()

    for emp in root.findall("employee"):

        if emp.find("id").text == id:

            root.remove(emp)

            tree.write(XML_FILE)

            return Response(
                "<message>Employee Deleted Successfully</message>",
                mimetype="application/xml"
            )

    return Response(
        "<message>Employee Not Found</message>",
        mimetype="application/xml",
        status=404
    )


if __name__ == "__main__":
    app.run(debug=True)