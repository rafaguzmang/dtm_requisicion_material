{
    "name":"Requisición de Material",

    'version': '1.0',
    'author': "Rafael Guzmán",
    "description": "Modulo para solicitar material",
    "depends":["dtm_diseno","dtm_hr"],
    "data":[
        'security/res_groups.xml',
        'security/ir.model.access.csv',
        #Views
        'views/dtm_requisicion_view.xml'
        #Menú
        #Reports
    ],
    'license': 'LGPL-3',
}

