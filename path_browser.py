import maya.cmds as cm
import os
from datetime import datetime

# --- RESET WINDOW --- #

if cm.window("pathBrowser", exists=True):
    cm.deleteUI("pathBrowser")
    
if cm.window("assetPathBroswer", exists=True):
    cm.deleteUI("assetPathBroswer")

if cm.window("shotPathBroswer", exists=True):
    cm.deleteUI("shotPathBroswer")

######################### --- SHOW ASSETS--- #########################

def showAsset (*args) :

    dir = cm.optionMenu (dirSel, query=True, value=True)
    asset = cm.optionMenu("selAsset", edit=True, dai=True)

    childSel = cm.optionMenu("selChild",en=False,edit=True)
    tom = cm.menuItem(label='TOM',p="selChild")

    # --- CHOIX CHARA --- #

    if dir == "CHARAS" : 

        asset = cm.optionMenu("selAsset",en=True,edit=True)
        samia = cm.menuItem(label='01_SAMIA',p="selAsset")
        tixe = cm.menuItem(label='02_TIXE',p="selAsset")
        guide = cm.menuItem(label='03_GUIDE',p="selAsset")
        child = cm.menuItem(label='04_CHILDREN',p="selAsset")
        tourist = cm.menuItem(label='05_TOURISTS',p="selAsset")

    # --- CHOIX PROPS --- #

    if dir == "PROPS" : 

        path = "P:/EXIT/04_ASSETS/PROPS/"

        propsList = os.listdir(path)

        asset = cm.optionMenu("selAsset",en=True,edit=True)

        for p in propsList :
            p = cm.menuItem(label=p,p="selAsset")           

    # --- CHOIX SETS --- #

    if dir == "SETS" : 

        path = "P:/EXIT/04_ASSETS/SETS/"

        setList = os.listdir(path)

        asset = cm.optionMenu("selAsset",en=True,edit=True)

        for s in setList :
            s = cm.menuItem(label=s,p="selAsset")

######################### --- SHOW CHILD--- #########################

def showChild (*args) :

    chara = cm.optionMenu (dirSel, query=True, value=True)
    child = cm.optionMenu (selAssets, query=True, value=True)

    pathChild = "P:/EXIT/04_ASSETS/CHARAS/04_CHILDREN/"
    childList = os.listdir(pathChild)

    # --- SELECTION MENU CHARA --- #

    if chara == "CHARAS" :

        if child == "04_CHILDREN" : 

            child = cm.optionMenu("selChild", edit=True, dai=True)
            child = cm.optionMenu("selChild",en=True,edit=True)

            for c in childList :

                c = cm.menuItem(label=c,p="selChild")
        
        else :

            child = cm.optionMenu("selChild",en=False,edit=True)
            tom = cm.menuItem(label='TOM',p="selChild")

    else :
        
        child = cm.optionMenu("selChild",en=False,edit=True)
        tom = cm.menuItem(label='TOM',p="selChild")

######################### --- SHOW SHOT--- #########################

def showShot (*args) :

    seq = cm.optionMenu (selSeq, query=True, value=True)
    selShot = cm.optionMenu("shot", edit=True, dai=True)

    if seq == "SEQ_0010" : 

        pathSeq10 = f"{pathSeq}SEQ_0010/"
        shot10List = os.listdir(pathSeq10)
        shot10List = [scenes for scenes in shot10List if not "LIGHT_RIG" in scenes]

        for s in shot10List :
            
            s = cm.menuItem(label=s,p="shot") 

    if seq == "SEQ_0020" : 

        pathSeq20 = f"{pathSeq}SEQ_0020/"
        shot20List = os.listdir(pathSeq20)
        shot20List = [scenes for scenes in shot20List if not "LIGHT_RIG" in scenes]

        for s in shot20List :
            
            s = cm.menuItem(label=s,p="shot")  

    if seq == "SEQ_0030" : 

        pathSeq30 = f"{pathSeq}SEQ_0030/"
        shot30List = os.listdir(pathSeq30)
        shot30List = [scenes for scenes in shot30List if not "LIGHT_RIG" in scenes]

        for s in shot30List :
            
            s = cm.menuItem(label=s,p="shot") 

    if seq == "SEQ_0040" : 

        pathSeq40 = f"{pathSeq}SEQ_0040/"
        shot40List = os.listdir(pathSeq40)
        shot40List = [scenes for scenes in shot40List if not "LIGHT_RIG" in scenes]

        for s in shot40List :
            
            s = cm.menuItem(label=s,p="shot") 

    if seq == "SEQ_0050" : 

        pathSeq50 = f"{pathSeq}SEQ_0050/"
        shot50List = os.listdir(pathSeq50)
        shot50List = [scenes for scenes in shot50List if not "LIGHT_RIG" in scenes]

        for s in shot50List :
            
            s = cm.menuItem(label=s,p="shot") 

######################### --- SHOW STEP--- #########################

def showStep (*args) :

     spe = cm.optionMenu(selSpe, query=True, value=True)

     if spe == "RENDER" :
         
         selStepShot = cm.optionMenu("selStepShot",en=True,edit=True)
    
     else :
        
        selStepShot = cm.optionMenu("selStepShot",en=False,edit=True)

################################################## --- SECOND WINDOW--- ##################################################

def getFileTime () :

    sa = cm.textScrollList(scene,query=True,si=True)
    stringReplace = sa[0]

    totalFilePath = os.path.join(pathAll, stringReplace)

    recoverTime = os.path.getmtime(totalFilePath)
    fileDate = datetime.fromtimestamp(recoverTime).strftime('%d/%m/%Y \n %H:%M')

    cm.text(fileTime, edit=True, label=str(fileDate))

#==============================# -- OPEN ASSET WINDOW -- #==============================#

def openAssetWindow (*args) :

    # --- RESET WINDOW --- #

    if cm.window("assetPathBroswer", exists=True):
        cm.deleteUI("assetPathBroswer")

    global scene, pathAll, fileTime, listFiles

    aWd = cm.window("assetPathBroswer",title="EXIT - ASSET PATH BROWSER", widthHeight=(350, 250),s=False)

    cm.columnLayout(adj=True,mar=5)

    cm.separator(style="none",h=10)
    cm.text(label="--- SCENE SELECTION ---",fn="boldLabelFont")
    cm.separator(style="none",h=10)

    directorySel = cm.optionMenu (dirSel, query=True, value=True)
    assetsSel = cm.optionMenu (selAssets, query=True, value=True)
    stepSel = cm.optionMenu (selStep, query=True, value=True)
    pbh = cm.checkBox(pbhCb,query=True,value=True)

    # --- CHARA SELECTION --- #

    if directorySel == "CHARAS" :

        # SAMIA OR GUIDE #

        if assetsSel == "01_SAMIA" or assetsSel == "03_GUIDE" : 

            if pbh :

                pathStart = "//tls-storage02/Prod/EXIT/04_ASSETS/CHARAS/"
                pathEnd = "/SCENES/CHARA/MAYA/"

                pathAll = pathStart+assetsSel+pathEnd

                listFiles = os.listdir(pathAll)
                listFiles = [scenes for scenes in listFiles if ".ma" in scenes]

                if listFiles :
                                            
                    listFiles.reverse()
                    scene = cm.textScrollList( numberOfRows=10, ams=False,append=listFiles,showIndexedItem=4,sii=1, dcc=lambda *args:openSceneAsset(),sc=getFileTime)

                else :
                    
                    cm.inViewMessage(amg="No Scene founded", fade=True, pos="midCenter",a=1, fts=10, bkc=0xce4848)

            else :                

                pathStart = "//tls-storage02/Prod/EXIT/04_ASSETS/CHARAS/"
                pathEnd = "/SCENES/CHARA/MAYA/"

                pathAll = pathStart+assetsSel+pathEnd+stepSel+"/"

                listFiles = os.listdir(pathAll)
                listFiles = [scenes for scenes in listFiles if ".xgen" not in scenes and ".mayaSwatches" not in scenes and ".abc" not in scenes]

                if listFiles :
                                            
                    listFiles.reverse()
                    scene = cm.textScrollList( numberOfRows=10, ams=False,append=listFiles,showIndexedItem=4,sii=1, dcc=lambda *args:openSceneAsset(),sc=getFileTime)

                else :
                    
                    cm.inViewMessage(amg="No Scene founded", fade=True, pos="midCenter",a=1, fts=10, bkc=0xce4848)

        # TIXE #

        if assetsSel == "02_TIXE" :
            
            if pbh :

                pathStart = "//tls-storage02/Prod/EXIT/04_ASSETS/CHARAS/"
                pathEnd = "/SCENES/MAYA/"

                pathAll = pathStart+assetsSel+pathEnd+"/"

                listFiles = os.listdir(pathAll)
                listFiles = [scenes for scenes in listFiles if ".ma" in scenes]

                if listFiles :

                    listFiles.reverse()
                    scene = cm.textScrollList( numberOfRows=10, ams=False,append=listFiles,showIndexedItem=4,sii=1,dcc=lambda *args:openSceneAsset(),sc=getFileTime)

                else :
                    
                    cm.inViewMessage(amg="No Scene founded", fade=True, pos="midCenter",a=1, fts=10, bkc=0xce4848)

            else :

                pathStart = "//tls-storage02/Prod/EXIT/04_ASSETS/CHARAS/"
                pathEnd = "/SCENES/MAYA/"

                pathAll = pathStart+assetsSel+pathEnd+stepSel+"/"

                listFiles = os.listdir(pathAll)
                listFiles = [scenes for scenes in listFiles if ".xgen" not in scenes and ".mayaSwatches" not in scenes] 

                if listFiles :

                    listFiles.reverse()
                    scene = cm.textScrollList( numberOfRows=10, ams=False,append=listFiles,showIndexedItem=4,sii=1,dcc=lambda *args:openSceneAsset(),sc=getFileTime)

                else :
                    
                    cm.inViewMessage(amg="No Scene founded", fade=True, pos="midCenter",a=1, fts=10, bkc=0xce4848)

        # CHILDREN OR TOURIST #

        if assetsSel == "04_CHILDREN" or assetsSel == "05_TOURISTS" :
            
            if pbh :

                child = cm.optionMenu(childSel,query=True,value=True)

                pathStart = "//tls-storage02/Prod/EXIT/04_ASSETS/CHARAS/"
                pathEnd = "/SCENES/MAYA/"

                pathAll = pathStart+assetsSel+"/"+child+pathEnd+"/"

                listFiles = os.listdir(pathAll)
                listFiles = [scenes for scenes in listFiles if ".ma" in scenes]

                if listFiles :

                    listFiles.reverse()
                    scene = cm.textScrollList( numberOfRows=10, ams=False,append=listFiles,showIndexedItem=4,sii=1,dcc=lambda *args:openSceneAsset(),sc=getFileTime)

                else :
                    
                    cm.inViewMessage(amg="No Scene founded", fade=True, pos="midCenter",a=1, fts=10, bkc=0xce4848)

            else :

                child = cm.optionMenu(childSel,query=True,value=True)

                pathStart = "//tls-storage02/Prod/EXIT/04_ASSETS/CHARAS/"
                pathEnd = "/SCENES/MAYA/"

                pathAll = pathStart+assetsSel+"/"+child+pathEnd+stepSel+"/"

                listFiles = os.listdir(pathAll)
                listFiles = [scenes for scenes in listFiles if ".xgen" not in scenes and ".mayaSwatches" not in scenes and ".abc" not in scenes]

                if listFiles :

                    listFiles.reverse()
                    scene = cm.textScrollList( numberOfRows=10, ams=False,append=listFiles,showIndexedItem=4,sii=1,dcc=lambda *args:openSceneAsset(),sc=getFileTime)

                else :
                    
                    cm.inViewMessage(amg="No Scene founded", fade=True, pos="midCenter",a=1, fts=10, bkc=0xce4848)

    # --- PROPS SELECTION --- #

    if directorySel == "PROPS" :

        if pbh :

            pathStart = "//tls-storage02/Prod/EXIT/04_ASSETS/PROPS/"
            pathEnd = "/SCENES/MAYA/"

            pathAll = pathStart+assetsSel+pathEnd+"/"

            listFiles = os.listdir(pathAll)
            listFiles = [scenes for scenes in listFiles if ".ma" in scenes]

            if listFiles :

                listFiles.reverse()
                scene = cm.textScrollList( numberOfRows=10, ams=False,append=listFiles,showIndexedItem=4,sii=1,dcc=lambda *args:openSceneAsset(),sc=getFileTime )

            else :
                
                cm.inViewMessage(amg="No Scene founded", fade=True, pos="midCenter",a=1, fts=10, bkc=0xce4848)

        else : 

            pathStart = "//tls-storage02/Prod/EXIT/04_ASSETS/PROPS/"
            pathEnd = "/SCENES/MAYA/"

            pathAll = pathStart+assetsSel+pathEnd+stepSel+"/"

            listFiles = os.listdir(pathAll)
            listFiles = [scenes for scenes in listFiles if ".xgen" not in scenes and ".mayaSwatches" not in scenes]

            if listFiles :

                listFiles.reverse()
                scene = cm.textScrollList( numberOfRows=10, ams=False,append=listFiles,showIndexedItem=4,sii=1,dcc=lambda *args:openSceneAsset(),sc=getFileTime )

            else :
                
                cm.inViewMessage(amg="No Scene founded", fade=True, pos="midCenter",a=1, fts=10, bkc=0xce4848)

    # --- SETS SELECTION --- #

    if directorySel == "SETS" :
        
        if pbh :

            pathStart = "//tls-storage02/Prod/EXIT/04_ASSETS/SETS/"
            pathEnd = "/SCENES/MAYA/"

            pathAll = pathStart+assetsSel+pathEnd+"/"

            listFiles = os.listdir(pathAll)
            listFiles = [scenes for scenes in listFiles if ".ma" in scenes]

            if listFiles :

                listFiles.reverse()    
                scene = cm.textScrollList( numberOfRows=10, ams=False,append=listFiles,showIndexedItem=4,sii=1,dcc=lambda *args:openSceneAsset(),sc=getFileTime )

            else :

                cm.inViewMessage(amg="No Scene founded", fade=True, pos="midCenter",a=1, fts=10, bkc=0xce4848)
    
        else :

            pathStart = "//tls-storage02/Prod/EXIT/04_ASSETS/SETS/"
            pathEnd = "/SCENES/MAYA/"

            pathAll = pathStart+assetsSel+pathEnd+stepSel+"/"

            listFiles = os.listdir(pathAll)
            listFiles = [scenes for scenes in listFiles if ".xgen" not in scenes and ".mayaSwatches" not in scenes]

            if listFiles :

                listFiles.reverse()    
                scene = cm.textScrollList( numberOfRows=10, ams=False,append=listFiles,showIndexedItem=4,sii=1,dcc=lambda *args:openSceneAsset(),sc=getFileTime )

            else :

                cm.inViewMessage(amg="No Scene founded", fade=True, pos="midCenter",a=1, fts=10, bkc=0xce4848)
            
    sa = cm.textScrollList(scene,query=True,si=True)
    stringReplace = sa[0]
    assetPath = pathAll + stringReplace

    cm.separator(style="none",h=10)

    fileTime = cm.text(label="file modified informations")

    cm.separator(style="none",h=10)

    cm.button(label="OPEN",bgc=[0.5,0.23,0.35],c=lambda *args:openSceneAsset())

    cm.separator(h=10)
    cm.text(label="Made by Thomas DEKOSTER-DUYCK", al="right",fn="smallObliqueLabelFont")

    cm.showWindow(aWd)

#==============================# -- OPEN SHOT WINDOW -- #==============================#

def openShotWindow (*args) :

    global scene, shotPathBase, pathAll, fileTime

    # --- RESET WINDOW --- #

    if cm.window("shotPathBroswer", exists=True):
        cm.deleteUI("shotPathBroswer")

    sWd = cm.window("shotPathBroswer",title="EXIT - SHOT PATH BROWSER", widthHeight=(350, 250),s=False)

    cm.columnLayout(adj=True,mar=5)

    cm.separator(style="none",h=10)
    cm.text(label="--- SCENE SELECTION ---",fn="boldLabelFont")
    cm.separator(style="none",h=10)

    seqValue = cm.optionMenu (selSeq, query=True, value=True)
    shotValue = cm.optionMenu (selShot, query=True, value=True)
    speValue = cm.optionMenu (selSpe, query=True, value=True)
    stepValue = cm.optionMenu (selStepShot,query=True,value=True)

    if speValue == "ANIM" :

        pathAll = f"//tls-storage02/Prod/EXIT/05_SHOTS/{seqValue}/{shotValue}/ANIM/SCENES/"
        shotPathBase = f"//tls-storage02/Prod/EXIT/05_SHOTS/{seqValue}/{shotValue}"
        shotList = os.listdir(pathAll)
        indice = ".txt"

        for s in shotList :
            if indice in s :
                shotList.remove(s)
            else :
                pass
        
        shotList.reverse()
        scene = cm.textScrollList( numberOfRows=10, ams=False,append=shotList,showIndexedItem=4,sii=1, dcc=lambda *args:openSceneShot(),sc=getFileTime)

    if speValue == "RENDER" :  

        shotPathBase = f"//tls-storage02/Prod/EXIT/05_SHOTS/{seqValue}/{shotValue}"

        if stepValue == "LIGHTING" :

            pathAll = f"//tls-storage02/Prod/EXIT/05_SHOTS/{seqValue}/{shotValue}/RENDER/MAYA/SCENES/LIGHTING/"
            shotList = os.listdir(pathAll)

            if shotList :

                indice = ".txt"

                for s in shotList :
                    if indice in s :
                        shotList.remove(s)
                    else :
                        pass
                
                shotList.reverse()
                scene = cm.textScrollList( numberOfRows=10, ams=False,append=shotList,showIndexedItem=4,sii=1, dcc=lambda *args:openSceneShot(),sc=getFileTime)
            
            else :

                cm.inViewMessage(amg="No Scene founded", fade=True, pos="midCenter",a=1, fts=10, bkc=0xce4848)

        if stepValue == "GROOM" :

            pathAll = f"//tls-storage02/Prod/EXIT/05_SHOTS/{seqValue}/{shotValue}/RENDER/MAYA/SCENES/GROOM/"
            shotList = os.listdir(pathAll)

            if shotList :

                indice = ".txt"

                for s in shotList :
                    if indice in s :
                        shotList.remove(s)
                    else :
                        pass
                
                shotList.reverse()
                scene = cm.textScrollList( numberOfRows=10, ams=False,append=shotList,showIndexedItem=4,sii=1, dcc=lambda *args:openSceneShot(),sc=getFileTime)

            else :

                cm.inViewMessage(amg="No Scene founded", fade=True, pos="midCenter",a=1, fts=10, bkc=0xce4848)

        if stepValue == "SET DRESS" :

            pathAll = f"//tls-storage02/Prod/EXIT/05_SHOTS/{seqValue}/{shotValue}/RENDER/MAYA/SCENES/SET_DRESS/"
            shotList = os.listdir(pathAll)

            if shotList :

                indice = ".txt"

                for s in shotList :
                    if indice in s :
                        shotList.remove(s)
                    else :
                        pass
                
                shotList.reverse()
                scene = cm.textScrollList( numberOfRows=10, ams=False,append=shotList,showIndexedItem=4,sii=1, dcc=lambda *args:openSceneShot(),sc=getFileTime)

            else :

                cm.inViewMessage(amg="No Scene founded", fade=True, pos="midCenter",a=1, fts=10, bkc=0xce4848)

    sa = cm.textScrollList(scene,query=True,si=True)
    stringReplace = sa[0]
    assetPath = pathAll + stringReplace

    cm.separator(style="none",h=10)

    fileTime = cm.text(label="file modified informations")

    cm.separator(style="none",h=10)

    cm.button("OPEN",bgc=[0.5,0.23,0.35],c=lambda *args:openSceneShot())

    cm.separator(h=10)
    cm.text(label="Made by Thomas DEKOSTER-DUYCK", al="right",fn="smallObliqueLabelFont")

    cm.showWindow(sWd)

######################### --- OPEN SCENE--- #########################

def openSceneAsset (*args) :

    sa = cm.textScrollList(scene,query=True,si=True)

    stringReplace = sa[0]

    cm.file(pathAll + stringReplace,open=True,force=True )  

    try:
        cm.loadPlugin("RenderMan_for_Maya.py")
        import rfm2.ui.prefs
        import rfm2.api.nodes as apinodes
        import prman as pr
        cm.setAttr("rmanGlobals.imageOutputDir","<ws>/OUT_RENDER/<scene>_v<version>", type="string")
        cm.setAttr("rmanGlobals.ocioConfig",1)

    except:
        pass
        
    cm.playbackOptions(min=1001,max=1100)
    setProject = pathAll.split("SCENES")[0]
    cm.workspace(setProject, openWorkspace=True) 

def openSceneShot (*args) :

    try:
        cm.loadPlugin("RenderMan_for_Maya.py")
        import rfm2.ui.prefs
        import rfm2.api.nodes as apinodes
        import prman as pr
    except:
        pass

    try :    
        cm.setAttr("rmanGlobals.imageOutputDir","<ws>/OUT_RENDER/<scene>_v<version>", type="string")
        cm.setAttr("rmanGlobals.ribOutputDir","<ws>/RENDER/MAYA/RENDERMAN/rib/<scene>/v<version>_t<take>", type="string")
        cm.setAttr("rmanGlobals.ocioConfig",1)
    except :
        pass

    ss = cm.textScrollList(scene,query=True,si=True)
    stringReplace = ss[0]

    cm.file(pathAll + stringReplace,open=True,force=True )  

    cm.playbackOptions(min=1001)
    cm.workspace(shotPathBase, openWorkspace=True) 

################################################## --- MAIN WINDOW--- ##################################################

def pathBrowser():
   
    global dirSel, selAssets, childSel, selStep, selSeq, pathSeq, selShot, selSpe,selStepShot, pbhCb

    pbWd = cm.window("pathBrowser", title="EXIT - PATH BROWSER", widthHeight=(550, 220),s=False)

    tabs = cm.tabLayout(innerMarginWidth=5, innerMarginHeight=5)

    ############ --- ASSET MENU --- ############

    assetMenu = cm.columnLayout(adj=True,p=tabs,mar=5)
  
    cm.separator(style="shelf",h=10)
    cm.text(label="--- ASSETS ---",fn="boldLabelFont")
    cm.separator(style="shelf",h=10)

    cm.separator(style="none",h=10)

    # --- MENU DEROULANT --- #

    cm.rowColumnLayout(nc=4,cs=([1,0],[2,10],[3,10],[4,10]),cat=[(1,"right",0)],rs=([1,5],[2,5],[3,5],[4,5]))
    
    cm.text(label="Directory Selection")

    dirSel = cm.optionMenu("selDir",cc=showAsset,w=200 )
    chara = cm.menuItem(label='CHARAS',p="selDir")
    props = cm.menuItem(label='PROPS',p="selDir")
    set = cm.menuItem(label='SETS',p="selDir")

    cm.text(label=" ")
    cm.text(label=" ")

    cm.text(label="Asset Selection")

    selAssets = cm.optionMenu("selAsset",cc=showChild,w=200)
    samia = cm.menuItem(label='01_SAMIA',p="selAsset")
    tixe = cm.menuItem(label='02_TIXE',p="selAsset")
    guide = cm.menuItem(label='03_GUIDE',p="selAsset")
    child = cm.menuItem(label='04_CHILDREN',p="selAsset")
    tourist = cm.menuItem(label='05_TOURISTS',p="selAsset")

    cm.text(label="Child Selection")

    childSel = cm.optionMenu('selChild',en=False)
    tom = cm.menuItem(label='CHILD_AGNES',p='selChild')

    def enable_stepMenu (*args) :
    
        cm.optionMenu(selStep,en=True,w=200,edit=True)

    def disable_stepMenu (*args) :

        cm.optionMenu(selStep,en=False,w=200,edit=True)

    cm.text(label="Step Selection")

    selStep = cm.optionMenu('selStep',en=True,w=200)
    mode = cm.menuItem(label='MODE',p='selStep')
    lookdev = cm.menuItem(label='LOOKDEV',p='selStep')
    groom = cm.menuItem(label='GROOM',p='selStep')
    rig = cm.menuItem(label='RIG',p='selStep')

    pbhCb = cm.checkBox(label="PBH",onc=disable_stepMenu, ofc=enable_stepMenu)

    cm.setParent("..")

    cm.separator(style="none",h=10)

    cm.button(label="OK",bgc=[0.5,0.23,0.35], c=lambda *args:openAssetWindow(),w=420)

    cm.separator(h=10)
    cm.text(label="Made by Thomas DEKOSTER-DUYCK", al="right",fn="smallObliqueLabelFont")

    cm.setParent("..")

    ############ --- SHOT MENU --- ############

    shotMenu = cm.columnLayout(adj=True,parent=tabs,mar=5)

    cm.separator(style="shelf",h=10)
    cm.text(label="--- SHOTS ---",fn="boldLabelFont")
    cm.separator(style="shelf",h=10)

    cm.separator(style="none",h=10)

    cm.rowColumnLayout(nc=4,cs=([1,0],[2,10],[3,10],[4,10]),rs=([1,5],[2,5],[3,5],[4,5]))

    # --- MENU DEROULANT SEQUENCES --- #

    cm.text("Sequence :")

    pathSeq = "P:/EXIT/05_SHOTS/"

    seqList = os.listdir(pathSeq)
    seqList.remove("ANIM")

    selSeq = cm.optionMenu('seq',en=True,w=150,cc=showShot) 

    for p in seqList :

        p = cm.menuItem(label=p,p="seq")  

    # --- MENU DEROULANT SHOT --- #

    cm.text("Shot :")

    selShot = cm.optionMenu('shot',en=True,w=150) 
    seq = cm.optionMenu (selSeq, query=True, value=True)

    if seq == "SEQ_0010" : 

        pathSeq10 = f"{pathSeq}SEQ_0010/"
        shot10List = os.listdir(pathSeq10)
        shot10List = [scenes for scenes in shot10List if not "LIGHT_RIG" in scenes]

        for s in shot10List :
            
            s = cm.menuItem(label=s,p="shot") 

    cm.setParent("..")

    cm.separator(style="single",h=10)

    cm.rowColumnLayout(nc=5,cs=([1,0],[2,10],[3,10],[4,10],[5,10]),rs=([1,5],[2,5],[3,5],[4,5],[5,5]))

    cm.text(label="Speciality :")

    selSpe = cm.optionMenu("selSpe",cc=showStep)
    anim = cm.menuItem(label='ANIM',p="selSpe")
    render = cm.menuItem(label='RENDER',p="selSpe")

    cm.text(label="Step :")

    selStepShot = cm.optionMenu("selStepShot",en=False)
    lighting = cm.menuItem(label='LIGHTING',p="selStepShot")
    groom = cm.menuItem(label='GROOM',p="selStepShot")
    setDress = cm.menuItem(label='SET DRESS',p="selStepShot")

    cm.button(l="OPEN",bgc=[0.5,0.23,0.35],w=150,c=lambda *args:openShotWindow())

    cm.setParent("..")

    cm.separator(h=10)
    cm.text(label="Made by Thomas DEKOSTER-DUYCK", al="right",fn="smallObliqueLabelFont")

    cm.tabLayout(tabs, edit=True, tabLabel=((assetMenu, "ASSET"), (shotMenu, "SHOT")))
    
    cm.showWindow(pbWd)
    
pathBrowser()