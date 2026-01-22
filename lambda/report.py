import json
import base64
import traceback
import sys
from fpdf import FPDF, Template
from lorem_text import lorem

count = 0
TEMPLATE_CACHE = []

def handler(event, context):
    
    print(f"Received event: {json.dumps(event)}")

    try:
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font('helvetica', size=14)

        text = lorem.paragraphs(50)

        pdf.cell(200, 10, txt='PDF report', ln=True, align='C')

        pdf.write(text=text)

        pdf_bytes = pdf.output(dest='S')

        encoded_pdf = base64.b64encode(pdf_bytes).decode('utf-8')

        template()
        

        return {
            'statusCode': 200,
            'body': encoded_pdf,
            'headers': {
                'Content-Disposition': 'attachment;filename=my_document.pdf',
                'Content-Type': 'application/pdf',
                'Count': len(TEMPLATE_CACHE)
            },
            'isBase64Encoded': True,
        }
    
    except Exception as e:
        print(f"An exception occurred: {e}")

        traceback.print_exc() 

        error_response = {
            "message": "Internal server error",
            "errorDetails": str(e) 
        }

        return {
            "statusCode": 500,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps(error_response)
        }

def template():
    global count
    count += 1

    elements = [
        { 'name': 'company_name', 'type': 'T', 'x1': 17.0, 'y1': 32.5, 'x2': 115.0, 'y2': 37.5, 'font': 'helvetica', 'size': 12.0, 'bold': 1, 'italic': 0, 'underline': 0,'align': 'C', 'text': '', 'priority': 2, 'multiline': False},
        { 'name': 'multiline_text', 'type': 'T', 'x1': 20, 'y1': 100, 'x2': 40, 'y2': 105, 'font': 'helvetica', 'size': 12, 'bold': 0, 'italic': 0, 'underline': 0, 'background': 0x88ff00, 'align': 'C', 'text': 'Lorem ipsum dolor sit amet, consectetur adipisici elit', 'priority': 2, 'multiline': True, 'wrapmode': 'WORD'},
        { 'name': 'box', 'type': 'B', 'x1': 15.0, 'y1': 15.0, 'x2': 185.0, 'y2': 260.0, 'font': 'helvetica', 'size': 0.0, 'bold': 0, 'italic': 0, 'underline': 0, 'align': 'C', 'text': None, 'priority': 0, 'multiline': False},
        { 'name': 'box_x', 'type': 'B', 'x1': 95.0, 'y1': 15.0, 'x2': 105.0, 'y2': 25.0, 'font': 'helvetica', 'size': 0.0, 'bold': 1, 'italic': 0, 'underline': 0, 'align': 'C', 'text': None, 'priority': 2, 'multiline': False},
        { 'name': 'line1', 'type': 'L', 'x1': 100.0, 'y1': 25.0, 'x2': 100.0, 'y2': 57.0, 'font': 'helvetica', 'size': 0, 'bold': 0, 'italic': 0, 'underline': 0, 'align': 'C', 'text': None, 'priority': 3, 'multiline': False},
        { 'name': 'barcode', 'type': 'BC', 'x1': 20.0, 'y1': 246.5, 'x2': 140.0, 'y2': 254.0, 'font': 'Interleaved 2of5 NT', 'size': 0.75, 'bold': 0, 'italic': 0, 'underline': 0, 'align': 'C', 'text': '200000000001000159053338016581200810081', 'priority': 3, 'multiline': False},
    ]

    f = Template(format="A4", elements=elements,
             title="Sample Invoice")
    f.add_page()
    f["company_name"] = "Sample Company"
    f.render(f"/tmp/template_{count}.pdf")

    my_list = [i for i in range(100000 * count)]
    print(f"List size: {sys.getsizeof(my_list)} bytes, count: {count}")

    TEMPLATE_CACHE.append({"template": f, "list": my_list})



