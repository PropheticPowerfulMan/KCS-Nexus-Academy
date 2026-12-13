from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor,white
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.graphics.barcode import createBarcodeDrawing
from PIL import Image
import json
root=Path('/academy');out=root/'public/user-manuals/documents';out.mkdir(parents=True,exist_ok=True)
logo=Path('/school-logo.jpg');shots=Path('/shots');W,H=595.276,841.89
font=next(Path('/usr/share/fonts').rglob('DejaVuSans.ttf')).parent
for name,file in [('Body','DejaVuSans.ttf'),('Bold','DejaVuSans-Bold.ttf')]:pdfmetrics.registerFont(TTFont(name,str(font/file)))
navy=HexColor('#14283d');ink=HexColor('#20394b');teal=HexColor('#287b7e');gold=HexColor('#cbb176');muted=HexColor('#587080')
def text(c,s,y,size=9.4,bold=False,color=ink):
 p=Paragraph(s,ParagraphStyle('body',fontName='Bold' if bold else 'Body',fontSize=size,leading=size*1.5,textColor=color))
 w,h=p.wrap(W-76,1000)
 assert y-h>65,s[:80]
 p.drawOn(c,38,y-h);return y-h-9
def chrome(c,lang,page):
 c.setFillColor(HexColor('#f2f3ed'));c.rect(0,0,W,H,fill=1,stroke=0)
 c.saveState();c.setFillAlpha(.04);c.drawImage(str(logo),(W-290)/2,(H-290)/2,290,290,mask='auto');c.restoreState()
 c.setFillColor(navy);c.rect(0,H-75,W,75,fill=1,stroke=0)
 c.saveState();clip=c.beginPath();clip.circle(55,H-39,22);c.clipPath(clip,stroke=0,fill=0);c.drawImage(str(logo),33,H-61,44,44,mask='auto');c.restoreState()
 c.setFillColor(gold);c.setFont('Bold',9);c.drawString(88,H-30,'KINSHASA CHRISTIAN SCHOOL')
 c.setFillColor(white);c.setFont('Body',8);c.drawString(88,H-48,'KCS NEXUS ACADEMY | LIBRARY')
 c.setStrokeColor(gold);c.line(36,58,W-36,58);c.setFillColor(muted);c.setFont('Body',7)
 c.drawString(38,43,'ACADEMY | 2026.12 | '+lang.upper());c.drawString(38,29,'academy.kinshasachristianschool.org')
 c.drawRightString(W-78,38,str(page)+' / 4');createBarcodeDrawing('QR',value='https://academy.kinshasachristianschool.org/',width=28,height=28).drawOn(c,W-67,22)
def heading(c,title):return text(c,title,H-105,23,True,navy)-6
def shot(c,name,y,height=225):
 im=Image.open(shots/name);iw,ih=im.size;scale=min((W-76)/iw,height/ih);ww,hh=iw*scale,ih*scale
 c.setFillColor(white);c.roundRect(36,y-height-2,W-72,height+4,8,fill=1,stroke=0);c.drawImage(str(shots/name),38+(W-76-ww)/2,y-hh,ww,hh,mask='auto');return y-height-14
def section(c,title,body,y):return text(c,body,text(c,title,y,11,True,teal))
content={
'en':{
'title':'Your school library','subtitle':'Library reader guide | Parents, staff, Media and Discipline',
'access':'One sign-in. Your recognised identity.','read':'Read, download and explore','role':'Your permissions and practical help',
'intro':'Find the books and institutional documents published by KCS. Your library workspace is linked to your existing school identity. This guide covers reader accounts; authorised academic leaders retain their separate management powers.',
'cover':'Use your KCS credentials at academy.kinshasachristianschool.org, or open Academy from Nexus. The system recognises your current authorised role. You do not choose or create a role at sign-in.',
'login':[
('1. Enter your credentials','Enter your KCS email or access code and the same institutional password used in Nexus AI. Use the eye button to check the password. If your account uses two-factor security, enter the requested security code.'),
('2. Open your recognised workspace','Select Enter Academy. Parents, general staff, Media and Discipline open a reader workspace. Teachers retain their teaching view; Principal, Senior Teacher and SuperAdmin use their currently authorised responsibilities. A role hint cannot grant additional powers.'),
('3. If sign-in fails','Check the identifier and password, then use the recovery link or contact the school. A blocked or archived identity must be reviewed by the authorised administration. The application never changes your role or another application password during sign-in.')],
'reading':[
('Library and documentary heritage','Library shows published reading resources. KCS documentary heritage groups school manuals and institutional publications. Use search, application and language filters to find the right title. An empty result may reflect a filter or restricted publication.'),
('Read or download','Read opens the book in its dedicated viewer. Use its page controls and available download action. Download keeps a local copy. Offline saving is offered only where the relevant button is available; private shared resources may still require an online session.')],
'permissions':[
('Parents and readers','Consult published books and documents, adjust language/theme preferences and use your guide. These accounts do not add, replace or withdraw library books and cannot inspect school-wide learner or teacher records.'),
('Targeted publications remain private','A resource shared with particular teachers or recipients remains limited to its authorised audience. Being able to enter the school library does not make every private teaching document public.'),
('Install the Academy PWA','Use Install Academy when offered, or your browser installation menu. Academy has its own installed application, icon and origin. Its identity remains distinct from Nexus and Assets. Browser and operating-system link capture settings determine which installed window opens.'),
('Your guide and sign-out','User manual opens the English/French edition in the full-screen viewer, with download controls. Sign out when finished, especially on a shared device. Do not share credentials or private documents.'),
('About these illustrations','The screenshots were captured at 3840 × 2160 in the isolated validation environment. They illustrate actual interface behaviour and do not show real family records. Edition: 13 December 2026.') ]},
'fr':{
'title':'Votre bibliothèque scolaire','subtitle':'Guide de lecture | Parents, personnel, Media et Discipline',
'access':'Une connexion. Votre identité reconnue.','read':'Lire, télécharger et explorer','role':'Vos droits et les réponses pratiques',
'intro':'Retrouvez les livres et les documents institutionnels publiés par KCS. Votre espace de bibliothèque est lié à votre identité scolaire existante. Ce guide concerne les comptes de lecture ; les responsables académiques habilités conservent leurs pouvoirs de gestion distincts.',
'cover':'Utilisez vos identifiants KCS sur academy.kinshasachristianschool.org ou ouvrez Academy depuis Nexus. Le système reconnaît votre rôle autorisé. Vous ne choisissez et ne créez aucun rôle lors de la connexion.',
'login':[
('1. Saisir vos identifiants','Indiquez votre e-mail ou code d’accès KCS et le même mot de passe institutionnel que dans Nexus AI. Le bouton œil permet de vérifier la saisie. Si votre compte utilise la double authentification, entrez le code de sécurité demandé.'),
('2. Retrouver votre espace','Cliquez sur Entrer dans Academy. Parents, personnel général, Media et Discipline disposent d’un espace de lecture. Les enseignants conservent leur espace pédagogique ; Principal, ST et SuperAdmin retrouvent leurs responsabilités autorisées. Une indication de rôle ne donne aucun droit supplémentaire.'),
('3. En cas d’échec','Vérifiez identifiant et mot de passe, puis utilisez la récupération ou contactez l’école. Une identité bloquée ou archivée nécessite une vérification administrative. La connexion ne modifie ni votre rôle ni le mot de passe d’une autre application.')],
'reading':[
('Bibliothèque et patrimoine documentaire','Bibliothèque présente les ressources de lecture publiées. Le patrimoine documentaire KCS regroupe manuels et publications institutionnelles. Utilisez recherche, application et langue pour trouver un titre. Un résultat vide peut provenir d’un filtre ou d’un accès restreint.'),
('Lire ou télécharger','Lire ouvre le livre dans son lecteur dédié. Utilisez les commandes de pages et le téléchargement disponible. Télécharger conserve une copie locale. La sauvegarde hors ligne est proposée seulement lorsqu’un bouton correspondant existe ; les ressources privées peuvent toujours exiger une connexion.')],
'permissions':[
('Parents et lecteurs','Consultez les livres et documents publiés, réglez langue et thème et ouvrez votre manuel. Ces comptes n’ajoutent, ne remplacent et ne retirent aucun livre. Ils n’accèdent pas aux dossiers généraux des élèves ou enseignants.'),
('Les publications ciblées restent privées','Une ressource partagée avec certains enseignants ou destinataires conserve son public autorisé. L’accès à la bibliothèque scolaire ne rend pas publics tous les documents pédagogiques privés.'),
('Installer la PWA Academy','Utilisez Installer Academy si proposé, ou le menu d’installation du navigateur. Academy possède sa propre application installée, son icône et son origine, distinctes de Nexus et de Patrimoine. Le navigateur et le système déterminent la capture des liens par les fenêtres installées.'),
('Votre manuel et la déconnexion','Manuel d’utilisation ouvre l’édition française ou anglaise dans le lecteur plein écran, avec téléchargement. Déconnectez-vous à la fin, surtout sur un appareil partagé. Ne communiquez ni identifiants ni documents privés.'),
('À propos des illustrations','Les captures ont été réalisées en 3840 × 2160 dans l’environnement de validation isolé. Elles illustrent les véritables écrans sans présenter de dossiers familiaux réels. Édition : 13 décembre 2026.') ]}}
for lang,d in content.items():
 c=canvas.Canvas(str(out/('academy-library-reader-'+lang+'.pdf')),pagesize=(W,H));c.setTitle('KCS Nexus Academy - '+d['title'])
 chrome(c,lang,1);y=heading(c,d['title']);y=text(c,d['subtitle'],y,12,color=muted);y=shot(c,'academy-library-reader-4k.png',y-8,260);y=text(c,d['intro'],y,10);text(c,d['cover'],y,10,True)
 c.showPage();chrome(c,lang,2);y=heading(c,d['access'])
 for title,body in d['login']:y=section(c,title,body,y)
 c.showPage();chrome(c,lang,3);y=heading(c,d['read']);y=shot(c,'academy-library-heritage-4k.png',y-8,245)
 for title,body in d['reading']:y=section(c,title,body,y)
 c.showPage();chrome(c,lang,4);y=heading(c,d['role'])
 for title,body in d['permissions']:y=section(c,title,body,y)
 c.showPage();c.save()
print(json.dumps({'guideLanguages':['en','fr'],'pagesEach':4,'officialLogo':True,'actual4kScreenshots':True}))

# Bind each reader edition to the generated PDF, never to a copied guide fingerprint.
import hashlib
catalogue_path=root/'public/user-manuals/catalogue.json'
entries=json.loads(catalogue_path.read_text())
labels={'parent':('Parent · Library reader','Parent · Lecture de la bibliothèque'),'staff':('Staff · Library reader','Personnel · Lecture de la bibliothèque'),'media':('Media · Library reader','Media · Lecture de la bibliothèque'),'discipline':('Discipline · Library reader','Discipline · Lecture de la bibliothèque')}
template=next(x for x in entries if x['app']=='academy' and x['language']=='en')
for role,names in labels.items():
 for i,lang in enumerate(['en','fr']):
  guide=out/('academy-library-reader-'+lang+'.pdf')
  item={**template,'role':role,'language':lang,'roleLabel':names[i],'edition':'2026.12 / 13-12-2026','file':'documents/'+guide.name,'sha256':hashlib.sha256(guide.read_bytes()).hexdigest(),'pages':4,'cover':'covers/academy-library-reader-'+lang+'.jpg','downloadName':'KCS-Academy-Library-Guide-'+lang.upper()+'.pdf'}
  entries=[x for x in entries if not(x['app']=='academy' and x['role']==role and x['language']==lang)]
  entries.append(item)
catalogue_path.write_text(json.dumps(entries,ensure_ascii=False))
