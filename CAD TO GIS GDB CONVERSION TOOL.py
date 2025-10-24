import arcpy

"""Python script that automates the import, layer classification, and conversion of CAD datasets into a multi-feature-class GDB template."""

# link to GDB
arcpy.env.workspace = r"D:\0- IFMI - Workspace\15- VO-21\2- VOs GDBs\VO_21.gdb"

# Fields that you need to update
fields_to_update = ['ProjectID','DesignHDate', 'G_Elevation_Source', 'ConstructionGDate', 'Ref_Drawing_ID', 'DesignGDate', 'NoofConduits', 'StreetName', 'InvertElevation',
               'toEquipment', 'last_edited_user', 'networkType', 'subDistrict', 'ownership', 'HoleInvertElevation', 'HoleAccessDiamLength',
                'Xcoordinate', 'City', 'created_date',  'Ycoordinate', 'opticalLength', 'ConstructionCompany',
                  'DuctMaterial', 'ManufactureName', 'CoverType', 'StartXCoordinate', 'HoleMaterial',
                     'StartDuctElevation', 'HoleDepth', 'AssetCondition', 'G_Elevation_Sorce', 'HoleDiameter', 'Manufacturer',
                       'categoryName', 'HoleWidth', 'FromSplice', 'HoleAccessDiameter', 'AssetStatus',
                         'HoleAccessDiamWidth', 'created_user', 'EndXCoordinate', 'AssetsCondition', 'siteName', 'OwnerOrSource',
                           'Elevation', 'FromStructure', 'DesignCompany', 'MountType', 'HoleLength',
                             'GLOBALID', 'InServiceHDate', 'ProximityToNetwork', 'Shape', 'SHAPE_Area', 'Enabled', 'StartYCoordinate', 'remarks', 'EndDuctElevation',
                               'NoofConnector', 'InputKVA', 'AssetType', 'ConstructionHDate', 'CoverMaterial', 'EndYCoordinate', 'dataSource',
                                  'AncillaryRole', 'LaderMaterial', 'last_edited_date', 'toStructure',
                                    'Assetcondition', 'ConnectorDiameter',  'NoofCables', 'Depth',
                                      'XCoordinate']

# ------------------------------------------------------------------------------
# ---------------------- Fields with value -------------------------------------
# 1- fields that been update in each VO
listfc =  ["ustnTelecomCableL", "ustnJunctionP", "ustnCCtvCameraP"] # fc of your database
Ref_Drawing_ID = '"R12-T07B24-IMI-XX-XX-SDW-IC-10116"'
ProjectID = '"R12-T07B24"'
created_date = '"8/1/2025"' # REFERE TO Me: GIS ENG
last_edited_date = '"8/1/2025"'

DesignGDate = '"12/12/2023"' # DATE IN THE DRAWING
DesignHDate = '"12/12/2023"'

ConstructionGDate = '"2/5/2025"' # IN EXCEL FILE, SENT BY FMI
ConstructionHDate = '"2/5/2025"'

FromStructure = '"Security Barrier"'
FromSplice = '"Security Barrier"'
toStructure = '"Contraction Village Housing"'
toEquipment = '"Contraction Village Housing"'


# 2- Fields rarelly updated
last_edited_user = '"IFMI"'
created_user = '"IFMI"'
ownership = '"IFMI"'
OwnerOrSource = '"IFMI"'

G_Elevation_Source = "3"
G_Elevation_Sorce = "3"
AssetType = "3"

AssetStatus = "2"
ProximityToNetwork = "2"
InputKVA = "2"
AssetCondition = "13"


Elevation = -0.8
InvertElevation = -0.8
Depth = -0.8
StartDuctElevation = -0.8
EndDuctElevation = -0.8

Xcoordinate = None
Ycoordinate = None
StartXCoordinate = None
StartYCoordinate = None
EndXCoordinate = None
EndYCoordinate = None

DesignCompany = "29"
ConstructionCompany = "29"

HoleDepth = 1080
HoleDiameter = 800
HoleAccessDiameter = 440
HoleInvertElevation = 1080
ConnectorDiameter = 11.5
NoofConnector = 1

LaderMaterial = '"No lader"'
CoverType = '"CAST IRON COVER"'
CoverMaterial = '"IRON"'
HoleMaterial = '"IRON"'
dataSource = '"TRSDC"'
City = '"TRSDC Project Site"'
MountType = '"WALL"'
DuctMaterial = '"PVC"'
AssetsCondition = '"New"'
subDistrict = '"Redsea"'
siteName = '"TRSDC PROJECT SITE"'
opticalLength = '"800M"'
networkType = '"ICT Network"'
categoryName = '"PRIMARY"'

HoleAccessDiamLength = 1220
HoleAccessDiamWidth = 620
HoleLength = 1400
HoleWidth = 800

ManufactureName = '"AFL"'
Manufacturer = '"AFL"'

AncillaryRole = 1
NoofConduits = 1
NoofCables = 1

# ----------------------------------------------------------------------------------------

x = 1
fieldsOfLoopedFc = []


for fc in listfc:
    for field in arcpy.ListFields(fc):
        fieldsOfLoopedFc.append(field.name)
    # print(fieldsOfLoopedFc)
    for fcField in fieldsOfLoopedFc:
        if fcField in fields_to_update:

            if fcField == "Ref_Drawing_ID":
                arcpy.management.CalculateField(
                in_table=fc,
                field=fcField,
                expression=Ref_Drawing_ID,
                expression_type="PYTHON3",
                code_block="",
                field_type="TEXT",
                enforce_domains="NO_ENFORCE_DOMAINS")

            elif fcField == "created_date" or fcField == "last_edited_date":
                arcpy.management.CalculateField(
                in_table=fc,
                field=fcField,
                expression=created_date,
                expression_type="PYTHON3",
                code_block="",
                field_type="TEXT",
                enforce_domains="NO_ENFORCE_DOMAINS")

            elif fcField == "DesignGDate" or fcField == "DesignHDate":
                arcpy.management.CalculateField(
                in_table=fc,
                field=fcField,
                expression=DesignGDate,
                expression_type="PYTHON3",
                code_block="",
                field_type="TEXT",
                enforce_domains="NO_ENFORCE_DOMAINS")

            elif fcField == "ConstructionGDate" or fcField == "ConstructionHDate":
                arcpy.management.CalculateField(
                in_table=fc,
                field=fcField,
                expression=ConstructionGDate,
                expression_type="PYTHON3",
                code_block="",
                field_type="TEXT",
                enforce_domains="NO_ENFORCE_DOMAINS")

            elif fcField == "FromStructure" or fcField == "FromSplice":
                arcpy.management.CalculateField(
                in_table=fc,
                field=fcField,
                expression=FromStructure,
                expression_type="PYTHON3",
                code_block="",
                field_type="TEXT",
                enforce_domains="NO_ENFORCE_DOMAINS")

            elif fcField == "toStructure" or fcField == "toEquipment":
                arcpy.management.CalculateField(
                in_table=fc,
                field=fcField,
                expression=toStructure,
                expression_type="PYTHON3",
                code_block="",
                field_type="TEXT",
                enforce_domains="NO_ENFORCE_DOMAINS")

            elif fcField == "last_edited_user" or fcField == "created_user" or fcField == "ownership" or fcField == "OwnerOrSource":
                arcpy.management.CalculateField(
                in_table=fc,
                field=fcField,
                expression=last_edited_user,
                expression_type="PYTHON3",
                code_block="",
                field_type="TEXT",
                enforce_domains="NO_ENFORCE_DOMAINS")

            elif fcField == "G_Elevation_Sorce" or fcField == "G_Elevation_Source":
                arcpy.management.CalculateField(
                in_table=fc,
                field=fcField,
                expression=G_Elevation_Source,
                expression_type="PYTHON3",
                code_block="",
                field_type="TEXT",
                enforce_domains="NO_ENFORCE_DOMAINS")

            elif fcField == "AssetType":
                arcpy.management.CalculateField(
                in_table=fc,
                field=fcField,
                expression=AssetType,
                expression_type="PYTHON3",
                code_block="",
                field_type="TEXT",
                enforce_domains="NO_ENFORCE_DOMAINS")

            elif fcField == "AssetStatus" or fcField == "ProximityToNetwork" or fcField == "InputKVA":
                arcpy.management.CalculateField(
                in_table=fc,
                field=fcField,
                expression=AssetStatus,
                expression_type="PYTHON3",
                code_block="",
                field_type="TEXT",
                enforce_domains="NO_ENFORCE_DOMAINS")

            elif fcField == "AssetCondition":
                arcpy.management.CalculateField(
                in_table=fc,
                field=fcField,
                expression=AssetCondition,
                expression_type="PYTHON3",
                code_block="",
                field_type="TEXT",
                enforce_domains="NO_ENFORCE_DOMAINS")

            elif fcField == "Elevation" or fcField == "InvertElevation" or fcField == "Depth" or fcField == "StartDuctElevation" or fcField == "EndDuctElevation":
                arcpy.management.CalculateField(
                in_table=fc,
                field=fcField,
                expression=Elevation,
                expression_type="PYTHON3",
                code_block="",
                field_type="TEXT",
                enforce_domains="NO_ENFORCE_DOMAINS")

            elif fcField == "StartXCoordinate": # if he just find this one he will fill the 3 rest
                arcpy.management.CalculateGeometryAttributes(
                in_features=fc,
                geometry_property="StartXCoordinate LINE_START_X;StartYCoordinate LINE_START_Y;EndXCoordinate LINE_END_X;EndYCoordinate LINE_END_Y",
                length_unit="",
                area_unit="",
                coordinate_system=None,
                coordinate_format="SAME_AS_INPUT")

            elif fcField == "Xcoordinate" and fc[-1] != "S": # skip if the feature class is a Shape layer and has X_COORDINATE
                arcpy.management.CalculateGeometryAttributes(
                in_features=fc,
                geometry_property="Xcoordinate POINT_X;Ycoordinate POINT_Y",
                length_unit="",
                area_unit="",
                coordinate_system=None,
                coordinate_format="SAME_AS_INPUT")

            elif fcField == "DesignCompany" or fcField == "ConstructionCompany":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=DesignCompany, expression_type="PYTHON3",
                               )
                
            elif fcField == "HoleDepth":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=HoleDepth, expression_type="PYTHON3",
                               )
                
            elif fcField == "HoleDiameter":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=HoleDiameter, expression_type="PYTHON3",
                               )
            
            elif fcField == "HoleAccessDiameter":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=HoleAccessDiameter, expression_type="PYTHON3",
                               )
                
            elif fcField == "HoleInvertElevation":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=HoleInvertElevation, expression_type="PYTHON3",
                               )
                
            elif fcField == "ConnectorDiameter":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=ConnectorDiameter, expression_type="PYTHON3",
                               )
                
            elif fcField == "NoofConnector":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=NoofConnector, expression_type="PYTHON3",
                               )
                
            elif fcField == "LaderMaterial":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=LaderMaterial, expression_type="PYTHON3",
                               )
                
            elif fcField == "CoverType":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=CoverType, expression_type="PYTHON3",
                               )
                
            elif fcField == "CoverMaterial":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=CoverMaterial, expression_type="PYTHON3",
                               )
                
            elif fcField == "HoleMaterial":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=HoleMaterial, expression_type="PYTHON3",
                               )
                
            elif fcField == "dataSource":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=dataSource, expression_type="PYTHON3",
                               )
                
            elif fcField == "City":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=City, expression_type="PYTHON3",
                               )
                
            elif fcField == "MountType":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=MountType, expression_type="PYTHON3",
                               )
                
            elif fcField == "DuctMaterial":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=DuctMaterial, expression_type="PYTHON3",
                               )
                
            elif fcField == "AssetsCondition":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=AssetsCondition, expression_type="PYTHON3",
                               )
                


            elif fcField == "subDistrict":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=subDistrict, expression_type="PYTHON3",
                               )
                
            elif fcField == "siteName":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=siteName, expression_type="PYTHON3",
                               )
                
            elif fcField == "opticalLength":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=opticalLength, expression_type="PYTHON3",
                               )
                
            elif fcField == "networkType":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=networkType, expression_type="PYTHON3",
                               )
                
            elif fcField == "categoryName":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=categoryName, expression_type="PYTHON3",
                               )
            


            elif fcField == "HoleAccessDiamLength":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=HoleAccessDiamLength, expression_type="PYTHON3",
                               )
                
            elif fcField == "HoleAccessDiamWidth":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=HoleAccessDiamWidth, expression_type="PYTHON3",
                               )
                
            elif fcField == "HoleLength":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=HoleLength, expression_type="PYTHON3",
                               )
                
            elif fcField == "HoleWidth":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=HoleWidth, expression_type="PYTHON3",
                               )
            
            elif fcField == "ManufactureName" or fcField == "Manufacturer":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=ManufactureName, expression_type="PYTHON3",
                               )
                
            elif fcField == "AncillaryRole":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=AncillaryRole, expression_type="PYTHON3",
                               )
            elif fcField == "NoofConduits":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=NoofConduits, expression_type="PYTHON3",
                               )
            elif fcField == "NoofCables":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=NoofCables, expression_type="PYTHON3",
                               )
                
            elif fcField == "ProjectID":
                arcpy.CalculateField_management(in_table=fc, field=fcField,
                                expression=ProjectID, expression_type="PYTHON3",
                               )
            else:
                continue
        else:
            continue
    print(f"This feature class {x} - {fc} is done!")
    x += 1
    fieldsOfLoopedFc.clear()
print("script is completed")