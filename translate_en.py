#!/usr/bin/env python3
"""
translate_en.py - Catalan -> English translation for MosaicEarth Capture (v0.4.2).

Run from the repository root BEFORE building:   python3 translate_en.py [--strict]

It rewrites the user-facing string literals in app/src/**/*.kt (it understands Kotlin
string templates such as "${count} fotos"), and the text of the embedded 3D viewer
(viewer-web/viewer.js and app/src/main/assets/viewer/index.html). Code, identifiers,
comments, resource names and persisted keys are never touched.
Re-running is safe (already translated text is left alone).
"""
import glob, os, re, sys

DATA = {
"kt_raw": {
"Operació incompleta.": "Operation incomplete.",
"L’operació no s’ha pogut completar. Comprova el fitxer, l’espai o la connexió.": "The operation couldn't be completed. Check the file, the available space or the connection.",
"No s’ha pogut desar la captura.": "Couldn't save the capture.",
"Visor 3D & GeoTIFF": "3D & GeoTIFF Viewer",
"Fotogrametria & 3DGS Mòbil": "Mobile Photogrammetry & 3DGS",
"Captura de Camp, Dron i 3DGS": "Field, Drone & 3DGS Capture",
"Captura fotos i vídeo o importa targetes SD de dron. Genera fotogrametria 3D, ortofotos GeoTIFF i Gaussian Splatting gratis al mòbil (0 €) o al núvol MosaicEarth.": "Capture photos and video or import drone SD cards. Generate 3D photogrammetry, GeoTIFF orthophotos and Gaussian Splatting for free on your phone (€0) or in the MosaicEarth cloud.",
"Nou projecte": "New project",
"Els teus projectes locals": "Your local projects",
"${projects.size} ${if (projects.size == 1) \\\"projecte\\\" else \\\"projectes\\\"}": "${projects.size} ${if (projects.size == 1) \\\"project\\\" else \\\"projects\\\"}",
"Encara no tens cap projecte al dispositiu": "You don't have any projects on this device yet",
"Crea un projecte per capturar amb la càmera, importar vídeos o llegir una targeta microSD de dron amb GPS EXIF.": "Create a project to capture with the camera, import videos or read a drone microSD card with EXIF GPS.",
"Elimina el projecte": "Delete project",
"Vols eliminar «${victim.title}» i totes les seves captures i models locals del dispositiu? Els actius ja pujats a MyEarth es conservaran al núvol.": "Delete “${victim.title}” and all its local captures and models from this device? Assets already uploaded to MyEarth will be kept in the cloud.",
"Projecte eliminat.": "Project deleted.",
"Elimina": "Delete",
"Cancel·la": "Cancel",
"$photos FOTOS · $videos VÍD": "$photos PHOTOS · $videos VID",
"$photos FOTOS": "$photos PHOTOS",
"Càmera ràpida": "Quick camera",
"Elimina projecte": "Delete project",
"Important de la galeria (${i + 1}/${uris.size})…": "Importing from gallery (${i + 1}/${uris.size})…",
"$importedCount fitxers importats al projecte.": "$importedCount files imported into the project.",
"Important carpeta / SD dron ($cur/$total)…": "Importing folder / drone SD ($cur/$total)…",
"Importats ${summary.photos} fotos i ${summary.videos} vídeos (${summary.gpsTagged} amb GPS EXIF).": "Imported ${summary.photos} photos and ${summary.videos} videos (${summary.gpsTagged} with EXIF GPS).",
"Fitxer exportat correctament.": "File exported successfully.",
"Elimina l’actiu local": "Delete local asset",
"Vols eliminar «${victim.name}» de l’emmagatzematge local del mòbil?": "Delete “${victim.name}” from this phone's local storage?",
"Actiu eliminat.": "Asset deleted.",
"Comparteix l’actiu": "Share asset",
"No hi ha cap aplicació per compartir el fitxer.": "No app available to share the file.",
"Ubicació": "Location",
"Captura": "Capture",
"Revisió (${captures.size})": "Review (${captures.size})",
"Processa": "Process",
"O importa arxius existents": "Or import existing files",
"Importa Galeria": "Import Gallery",
"Fotos, vídeos, HEIC, WebP": "Photos, videos, HEIC, WebP",
"Targeta SD / Dron": "SD Card / Drone",
"Carpeta DCIM + GPS EXIF": "DCIM folder + EXIF GPS",
"Al Mòbil · 0 €": "On Phone · €0",
"Importa actiu extern (.ply, .glb, .tif, .splat, .spz)": "Import external asset (.ply, .glb, .tif, .splat, .spz)",
"Cap model o ortofoto generat encara": "No model or orthophoto generated yet",
"Els núvols de punts (.ply), malles 3D (.glb), ortofotos (.tif), MDS (.tif) i Gaussian Splats apareixeran aquí per inspeccionar-los i pujar-los gratis (0 €) a MyEarth.": "Point clouds (.ply), 3D meshes (.glb), orthophotos (.tif), DSMs (.tif) and Gaussian Splats will appear here so you can inspect them and upload them for free (€0) to MyEarth.",
"A MYEARTH": "ON MYEARTH",
"Elimina actiu": "Delete asset",
"Visualitza": "View",
"Actualitza (0 €)": "Update (€0)",
"Puja a MyEarth (0 €)": "Upload to MyEarth (€0)",
"Compte MosaicEarth MyEarth": "MosaicEarth MyEarth Account",
"SESSIÓ ACTIVA": "SIGNED IN",
"Servidor: ${session.origin}\\nPots pujar gratuïtament (0,00 €) qualsevol actiu generat al mòbil o llançar treballs al núvol GPU.": "Server: ${session.origin}\\nYou can upload any asset generated on your phone for free (€0.00) or launch jobs on the GPU cloud.",
"Tanca sessió": "Sign out",
"D’acord": "OK",
"Inicia sessió a MosaicEarth": "Sign in to MosaicEarth",
"Connecta el teu compte (${api.origin}) per sincronitzar models locals per 0,00 € a MyEarth o processar amb GPU al núvol.": "Connect your account (${api.origin}) to sync local models to MyEarth for €0.00 or process on the cloud GPU.",
"Correu electrònic": "Email",
"Contrasenya": "Password",
"Inicia sessió": "Sign in",
"Pujada gratuïta a MyEarth (0,00 €)": "Free upload to MyEarth (€0.00)",
"L’actiu processat al mòbil es transferirà per blocs amb verificació SHA-256 i es publicarà com a privat a MyEarth sense cap cost.": "The asset processed on your phone will be transferred in chunks with SHA-256 verification and published as private on MyEarth at no cost.",
"Crea projecte nou: ${project.title}": "Create new project: ${project.title}",
"Sense MyMosaic opcional": "No optional MyMosaic",
"Pujant gratis a MyEarth ($pct%)…": "Uploading to MyEarth for free ($pct%)…",
"Pujat gratuïtament a MyEarth (0,00 €)!": "Uploaded to MyEarth for free (€0.00)!",
"Puja ara (0,00 €)": "Upload now (€0.00)",
"El fitxer no té nom.": "The file has no name.",
"Tria un fitxer .ply, .glb, .tif, .splat o .spz.": "Choose a .ply, .glb, .tif, .splat or .spz file.",
"Nou projecte de captura": "New capture project",
"Nom del projecte": "Project name",
"Tipus d’escena": "Scene type",
"Crea projecte": "Create project",
"Ubicació recent no disponible. Pots introduir-la manualment o importar fotos amb GPS EXIF.": "No recent location available. You can enter it manually or import photos with EXIF GPS.",
"Ubicació obtinguda · precisió ±${location.accuracy.toInt()} m.": "Location acquired · accuracy ±${location.accuracy.toInt()} m.",
"Ubicació opcional. Pots introduir-la manualment.": "Location is optional. You can enter it manually.",
"Ubicació WGS84 i detalls": "WGS84 location and details",
"Descripció": "Description",
"Coordenades WGS84 (s’emplenen automàticament quan les fotos tenen GPS EXIF de dron o mòbil).": "WGS84 coordinates (filled in automatically when photos carry EXIF GPS from a drone or phone).",
"Latitud": "Latitude",
"Longitud": "Longitude",
"Usa la ubicació actual del dispositiu": "Use the device's current location",
"Visibilitat privada per defecte a MyEarth.": "Private visibility by default on MyEarth.",
"Desa": "Save",
"Auto · Solap.": "Auto · Overlap",
"Manual ràpid": "Quick manual",
"Cada 1,5 s": "Every 1.5 s",
"Vídeo 3DGS": "3DGS video",
"Càmera Fotogramètrica a Pantalla Completa": "Full-Screen Photogrammetry Camera",
"Disparador instantani sense pauses, control de solapament en temps real i mode mans lliures automàtic.": "Instant shutter with no pauses, real-time overlap control and an automatic hands-free mode.",
"PASSADA $pass": "PASS $pass",
"$photoCount fotos · $videoCount vídeos": "$photoCount photos · $videoCount videos",
"+ Passada": "+ Pass",
"Obre Càmera Ràpida (Pantalla Completa)": "Open Quick Camera (Full Screen)",
"Cal permís de càmera": "Camera permission required",
"Autoritza l’accés a la càmera posterior per utilitzar el visor a pantalla completa i l’assistent de solapament.": "Allow access to the rear camera to use the full-screen viewfinder and the overlap assistant.",
"Torna": "Back",
"Activa càmera": "Enable camera",
"No s’ha pogut iniciar la càmera posterior.": "Couldn't start the rear camera.",
"Torna al projecte": "Back to project",
"Fet ($displayedCount)": "Done ($displayedCount)",
"Nova passada": "New pass",
"Fantasma foto anterior": "Ghost of previous photo",
"Graella": "Grid",
"REC %02d:%02d · Mou-te suaument": "REC %02d:%02d · Move smoothly",
"Revisa les fotos": "Review photos",
"No s’ha pogut desar el vídeo.": "Couldn't save the video.",
"Disparador": "Shutter",
"Reinicia referència de solapament": "Reset overlap reference",
"Prem el botó central per iniciar l’Auto-Solapament": "Press the center button to start Auto-Overlap",
"Fes la 1a foto per activar la guia de solapament": "Take the 1st photo to activate the overlap guide",
"Mou el mòbil més suaument (imatge moguda)": "Move the phone more smoothly (blurry image)",
"Poca textura visual — enfoca detalls o vores": "Low visual texture — aim at details or edges",
"Continua avançant… · Solapament ${pct ?: 95}%": "Keep moving… · Overlap ${pct ?: 95}%",
"Punt òptim (${pct}%) · Capturant automàticament!": "Sweet spot (${pct}%) · Capturing automatically!",
"Solapament òptim (${pct}%) · Dispara ara!": "Optimal overlap (${pct}%) · Shoot now!",
"Al límit (${pct}%) · Fes foto abans d’allunyar-te més!": "At the limit (${pct}%) · Take a photo before moving further away!",
"Poc solapament (${pct}%)! Torna una mica enrere": "Low overlap (${pct}%)! Move back a little",
"AUTO ACTIU": "AUTO ON",
"MosaicEarth ha retornat HTTP $code.": "MosaicEarth returned HTTP $code.",
"El servidor no exposa un contracte MosaicEarth Capture v1 vàlid.": "The server doesn't expose a valid MosaicEarth Capture v1 contract.",
"El fitxer local no existeix o és buit.": "The local file doesn't exist or is empty.",
"Identificador cloud invàlid.": "Invalid cloud identifier.",
"Confirmat": "Confirmed",
"Fotogrametria pesada OpenDroneMap i 3DGS d’alta precisió als servidors GPU": "Heavy OpenDroneMap photogrammetry and high-precision 3DGS on GPU servers",
"El connector cloud no té cap servidor configurat en aquesta compilació.": "The cloud connector has no server configured in this build.",
"Inicia sessió amb el teu compte MosaicEarth (${api.origin}) per processar al núvol amb el teu pla o pagament per ús.": "Sign in with your MosaicEarth account (${api.origin}) to process in the cloud with your plan or pay-as-you-go.",
"Correu electrònic MosaicEarth": "MosaicEarth email",
"No s’han pogut carregar els perfils i projectes de MosaicEarth Cloud.": "Couldn't load MosaicEarth Cloud profiles and projects.",
"Torna-ho a provar": "Try again",
"Fotogrametria Cloud": "Cloud Photogrammetry",
"Perfil de processament": "Processing profile",
"Tria el perfil de qualitat": "Choose the quality profile",
"Productes fotogramètrics (OpenDroneMap)": "Photogrammetric products (OpenDroneMap)",
"MDS (.tif)": "DSM (.tif)",
"MDT Terreny (.tif)": "DTM Terrain (.tif)",
"Destinació a MyEarth": "Destination on MyEarth",
"Projecte privat nou: ${project.title}": "New private project: ${project.title}",
"Imatges": "Images",
"Mida pujada": "Upload size",
"Nitidesa": "Sharpness",
"Òptima": "Optimal",
"$blurred baixes": "$blurred low",
"Selecciona com a mínim $minPhotos fotografies a Revisió per enviar aquest treball al núvol.": "Select at least $minPhotos photos in Review to send this job to the cloud.",
"Calcula pressupost i processa al núvol": "Get quote and process in the cloud",
"Pressupost MosaicEarth Cloud": "MosaicEarth Cloud quote",
"${request.count} imatges ·": "${request.count} images ·",
"Inclòs al teu pla actiu (0,00 €)": "Included in your active plan (€0.00)",
"Import: %.2f € · Cartera: %.2f € · Pagament Stripe: %.2f €": "Amount: €%.2f · Wallet: €%.2f · Stripe payment: €%.2f",
"Import: %.2f € (es descomptarà de la cartera: %.2f €)": "Amount: €%.2f (will be deducted from your wallet: €%.2f)",
"Es pujaran primer les imatges amb verificació SHA-256 i tot seguit s’obrirà el pagament segur amb Stripe.": "Images will be uploaded first with SHA-256 verification, then secure payment with Stripe will open.",
"El pressupost ha caducat. Demana’n un de nou.": "The quote has expired. Request a new one.",
"Puja i paga amb Stripe": "Upload and pay with Stripe",
"Confirma i processa": "Confirm and process",
"Import final: %.2f €": "Final amount: €%.2f",
"Paga amb Stripe": "Pay with Stripe",
"Ja he pagat": "I've paid",
"Pausa": "Pause",
"Reprèn": "Resume",
"Resultat aprovat": "Result approved",
"Vincula a MyMosaic": "Link to MyMosaic",
"Desa a MyEarth / MyMosaic": "Save to MyEarth / MyMosaic",
"El resultat ja és privat al teu espai MyEarth. Opcionalment pots afegir-lo directament a un MyMosaic:": "The result is already private in your MyEarth space. Optionally, you can add it directly to a MyMosaic:",
"Sense MyMosaic addicional": "No additional MyMosaic",
"Resultat vinculat a MyEarth.": "Result linked to MyEarth.",
"Confirma": "Confirm",
"Tanca": "Close",
"Sessió caducada o accés denegat. Torna a iniciar sessió.": "Session expired or access denied. Please sign in again.",
"Resposta cloud o dades locals invàlides.": "Invalid cloud response or local data.",
"El servidor no compleix el contracte Capture v1.": "The server doesn't comply with the Capture v1 contract.",
"$title · Resultat Cloud": "$title · Cloud Result",
"Estat desconegut: $state": "Unknown state: $state",
"Connexió o processament en curs. Actualitzant automàticament…": "Connection or processing in progress. Updating automatically…",
"Transferència MosaicEarth": "MosaicEarth Transfer",
"Sincronitzant captures amb MosaicEarth Cloud…": "Syncing captures with MosaicEarth Cloud…",
"Pujant captures a MosaicEarth": "Uploading captures to MosaicEarth",
"Pendent de pagament Stripe": "Awaiting Stripe payment",
"En cua al servidor GPU": "Queued on the GPU server",
"Processant al núvol MosaicEarth": "Processing in the MosaicEarth cloud",
"Verificant qualitat": "Verifying quality",
"Resultat aprovat i descarregat": "Result approved and downloaded",
"El processament ha fallat": "Processing failed",
"Cancel·lat": "Cancelled",
"Quality Gate rebutjat": "Quality Gate rejected",
"Ja hi ha un entrenament actiu": "A training run is already active",
"Ja hi ha un entrenament actiu.": "A training run is already active.",
"Carregant el conjunt": "Loading dataset",
"El motor ha deixat de respondre.": "The engine stopped responding.",
"Entrenant": "Training",
"No s’ha pogut desar el PLY.": "Couldn't save the PLY.",
"Gaussian Splat desat ($totalIterations iteracions)": "Gaussian Splat saved ($totalIterations iterations)",
"Entrenament interromput": "Training interrupted",
"La biblioteca nativa Brush no es pot carregar.": "The native Brush library can't be loaded.",
"Entrenament Brush 3DGS": "Brush 3DGS Training",
"3D Gaussian Splatting local (GPU Vulkan)": "Local 3D Gaussian Splatting (Vulkan GPU)",
"$step / $totalIterations iteracions": "$step / $totalIterations iterations",
"Preparat": "Prepared",
"Cal un dispositiu Android 12+ ARM64 amb Vulkan per al motor GPU Brush.": "An Android 12+ ARM64 device with Vulkan is required for the Brush GPU engine.",
"Memòria RAM disponible insuficient.": "Not enough available RAM.",
"Espai d’emmagatzematge lliure insuficient.": "Not enough free storage space.",
"Bateria massa baixa per entrenar.": "Battery too low to train.",
"Dispositiu massa calent per entrenar.": "Device too hot to train.",
"ZIP fora del pressupost de 256 MiB.": "ZIP exceeds the 256 MiB budget.",
"Ruta ZIP invàlida.": "Invalid ZIP path.",
"Índex ZIP invàlid.": "Invalid ZIP index.",
"ZIP descomprimit massa gran.": "Decompressed ZIP is too large.",
"Cal un ZIP COLMAP o Nerfstudio amb entre 2 i 250 imatges calibrades.": "A COLMAP or Nerfstudio ZIP with 2 to 250 calibrated images is required.",
"No s’ha pogut iniciar el servei": "Couldn't start the service",
"Motor Local On-Device": "Local On-Device Engine",
"100% gratuït al mòbil · Pujada verificada a MyEarth per 0,00 €": "100% free on your phone · Verified upload to MyEarth for €0.00",
"0,00 € LOCAL": "€0.00 LOCAL",
"Seleccionades": "Selected",
"RAM lliure": "Free RAM",
"Motor 3D": "3D engine",
"Activa avisos de progrés en segon pla": "Enable background progress notifications",
"Fotogrametria & Orto": "Photogrammetry & Ortho",
"Productes a generar": "Products to generate",
"Tria 1 o més": "Choose 1 or more",
"Núvol PLY": "PLY point cloud",
"Punts 3D + color": "3D points + color",
"Malla GLB": "GLB mesh",
"3D + textura UV": "3D + UV texture",
"Ortofoto TIF": "TIF orthophoto",
"Elevació MDS": "DSM elevation",
"Model superfície": "Surface model",
"Tipus d’escena i geometria": "Scene type and geometry",
"Aeri / Dron / Terreny": "Aerial / Drone / Terrain",
"Objecte / Façana 360°": "Object / Facade 360°",
"Perfil de qualitat": "Quality profile",
"Paràmetres avançats (resolució, densitat, GSD)": "Advanced parameters (resolution, density, GSD)",
"Resolució màxima d’imatge": "Maximum image resolution",
"Densitat del núvol MVS": "MVS cloud density",
"Atles de textura (.glb)": "Texture atlas (.glb)",
"Automàtic": "Automatic",
"Resolució GSD Ortofoto / MDS": "Orthophoto / DSM GSD resolution",
"Selecciona com a mínim 3 fotografies a Revisió o Captura per iniciar la fotogrametria.": "Select at least 3 photos in Review or Capture to start photogrammetry.",
"Executa fotogrametria al mòbil (0 €)": "Run photogrammetry on phone (€0)",
"Entrenament 3D Gaussian Splatting": "3D Gaussian Splatting training",
"Calibra automàticament les càmeres amb RootSIFT + Bundle Adjustment i genera un model 3D Gaussian Splat (.ply) llest per al visor 3D i el globus de MosaicEarth.": "Automatically calibrates the cameras with RootSIFT + Bundle Adjustment and generates a 3D Gaussian Splat model (.ply) ready for the 3D viewer and the MosaicEarth globe.",
"Surfel Splat Ràpid": "Fast Surfel Splat",
"Iteracions d’optimització": "Optimization iterations",
"Límit màxim de splats": "Maximum splat limit",
"Resolució d’entrenament": "Training resolution",
"Selecciona com a mínim 3 fotografies (o extreu fotogrames d’un vídeo) per generar un Gaussian Splat.": "Select at least 3 photos (or extract frames from a video) to generate a Gaussian Splat.",
"Genera Gaussian Splat al mòbil (0 €)": "Generate Gaussian Splat on phone (€0)",
"Entrena des d’un ZIP COLMAP / Nerfstudio": "Train from a COLMAP / Nerfstudio ZIP",
"EN CURS · ${current.percent}%": "IN PROGRESS · ${current.percent}%",
"COMPLETAT": "COMPLETED",
"ESTAT": "STATUS",
"Obre Models per visualitzar o pujar gratis (0 €)": "Open Models to view or upload for free (€0)",
"3DGS DESAT": "3DGS SAVED",
"No s’ha pogut enviar la cancel·lació.": "Couldn't send the cancellation.",
"${current.iteration} / ${current.totalIterations} iteracions GPU": "${current.iteration} / ${current.totalIterations} GPU iterations",
"Visualitza el Gaussian Splat generat": "View the generated Gaussian Splat",
"Ràpid (Camp)": "Fast (Field)",
"Equilibrat": "Balanced",
"Alta qualitat": "High quality",
"Baixa": "Low",
"Mitjana": "Medium",
"Alta": "High",
"Iniciant fotogrametria local…": "Starting local photogrammetry…",
"Calibrant càmeres SfM per a Gaussian Splatting…": "Calibrating SfM cameras for Gaussian Splatting…",
"Ja hi ha una reconstrucció local en curs.": "A local reconstruction is already in progress.",
"Preparant imatges…": "Preparing images…",
"El motor natiu C++ OpenCV de fotogrametria no s’ha pogut carregar en aquest dispositiu.": "The native C++ OpenCV photogrammetry engine couldn't be loaded on this device.",
"Projecte no trobat.": "Project not found.",
"Selecciona com a mínim 3 fotografies per iniciar la reconstrucció.": "Select at least 3 photos to start the reconstruction.",
"Reconstrucció cancel·lada.": "Reconstruction cancelled.",
"Error durant la reconstrucció local.": "Error during local reconstruction.",
"No s’han pogut orientar les imatges.": "Couldn't orient the images.",
"${project.title} · Núvol de punts (${res.densePoints} pts)": "${project.title} · Point cloud (${res.densePoints} pts)",
"${project.title} · Malla 3D (${res.meshTriangles} tris)": "${project.title} · 3D mesh (${res.meshTriangles} tris)",
"Malla 3D GLB": "GLB 3D mesh",
"${project.title} · Ortofoto ($gsdCmStr)": "${project.title} · Orthophoto ($gsdCmStr)",
"Ortofoto GeoTIFF": "GeoTIFF orthophoto",
"${project.title} · Model d’Elevació MDS": "${project.title} · DSM Elevation Model",
"MDS GeoTIFF": "DSM GeoTIFF",
"La reconstrucció ha finalitzat però no s’ha generat cap producte.": "The reconstruction finished but no products were generated.",
"Completat (${res.imagesRegistered}/${res.imagesTotal} càmeres):": "Completed (${res.imagesRegistered}/${res.imagesTotal} cameras):",
"No s’han pogut calibrar les càmeres per a Gaussian Splatting.": "Couldn't calibrate the cameras for Gaussian Splatting.",
"Poses calibrades (${res.imagesRegistered}/${res.imagesTotal}). Entrenant 3DGS amb GPU Vulkan…": "Poses calibrated (${res.imagesRegistered}/${res.imagesTotal}). Training 3DGS on the Vulkan GPU…",
"No s’ha pogut generar el model Gaussian Splat PLY.": "Couldn't generate the Gaussian Splat PLY model.",
"Gaussian Splat generat localment ($splatCount splats).": "Gaussian Splat generated locally ($splatCount splats).",
"Reconstrucció 3D local": "Local 3D reconstruction",
"Gaussian Splatting local": "Local Gaussian Splatting",
"Fotogrametria local": "Local photogrammetry",
"El fitxer de captura és buit.": "The capture file is empty.",
"No s’ha pogut desar el fitxer.": "Couldn't save the file.",
"No s’ha pogut llegir el fitxer seleccionat.": "Couldn't read the selected file.",
"No s’ha pogut accedir a la carpeta o targeta SD.": "Couldn't access the folder or SD card.",
"No s’han trobat fotografies (JPG/PNG/WEBP/HEIC) ni vídeos (MP4/MOV) a la carpeta seleccionada.": "No photos (JPG/PNG/WEBP/HEIC) or videos (MP4/MOV) found in the selected folder.",
"No s’ha pogut importar cap fitxer vàlid de la carpeta.": "Couldn't import any valid file from the folder.",
"Format d’imatge no compatible. Usa JPG, PNG, WEBP o HEIC.": "Unsupported image format. Use JPG, PNG, WEBP or HEIC.",
"No s’ha pogut llegir la durada.": "Couldn't read the duration.",
"Vídeo sense amplada.": "Video has no width.",
"Vídeo sense alçada.": "Video has no height.",
"Tria un interval més llarg per extreure fins a 600 fotogrames.": "Choose a longer interval to extract up to 600 frames.",
"Cal una fotografia JPEG.": "A JPEG photo is required.",
"Mapeig aeri / Dron (SD)": "Aerial mapping / Drone (SD)",
"Importa les fotos des de la targeta SD o carpeta DCIM del dron amb un solapament del 70–80%.": "Import the photos from the drone's SD card or DCIM folder with 70–80% overlap.",
"Revisa la nitidesa i verifica que les metadades GPS EXIF s’han detectat automàticament.": "Check sharpness and verify that the EXIF GPS metadata was detected automatically.",
"Genera núvol de punts, malla 3D, ortofoto GeoTIFF i MDS localment (0 €) o al núvol.": "Generate a point cloud, 3D mesh, GeoTIFF orthophoto and DSM locally (€0) or in the cloud.",
"Terreny / Topografia": "Terrain / Surveying",
"Recorre la parcel·la o talús amb preses solapades mantenint l’horitzó o vista elevada.": "Walk the plot or slope taking overlapping shots, keeping the horizon or an elevated view.",
"Afegeix una segona passada creuada o obliqua per reforçar la geometria i l’elevació.": "Add a second crossed or oblique pass to strengthen the geometry and elevation.",
"Processa en mode aeri/terreny per obtenir MDS i ortofoto georeferenciats.": "Process in aerial/terrain mode to get a georeferenced DSM and orthophoto.",
"Objecte petit": "Small object",
"Enquadra l’objecte sencer i fes una volta completa.": "Frame the whole object and walk a full circle around it.",
"Repeteix la volta des d’una altra alçada.": "Repeat the circle from a different height.",
"Fes passades curtes pels detalls i les zones ocultes.": "Make short passes for details and hidden areas.",
"Escultura": "Sculpture",
"Fes una volta mantenint la base dins el quadre.": "Do a full circle keeping the base inside the frame.",
"Canvia d’alçada i inclou la part posterior.": "Change height and include the back.",
"Afegeix preses obliqües de les cavitats i els volums.": "Add oblique shots of the cavities and volumes.",
"Cobreix cada costat accessible amb preses solapades.": "Cover every accessible side with overlapping shots.",
"Combina vistes generals, obliqües i de detall.": "Combine wide, oblique and detail views.",
"Revisa les parts altes, la base i les zones tapades.": "Check the upper parts, the base and the occluded areas.",
"Façana": "Facade",
"Mou-te lateralment amb solapament entre preses.": "Move sideways with overlap between shots.",
"Fes una passada obliqua en cada sentit.": "Make an oblique pass in each direction.",
"Alterna la distància i cobreix les parts altes i baixes.": "Vary the distance and cover the upper and lower parts.",
"Edifici": "Building",
"Cobreix les cares accessibles i travessa les cantonades.": "Cover the accessible faces and go around the corners.",
"Repeteix des d’una distància diferent.": "Repeat from a different distance.",
"Revisa el coronament i la connexió amb el terra.": "Check the roofline and the connection with the ground.",
"Carrer": "Street",
"Fes una passada lenta amb vistes laterals solapades.": "Make a slow pass with overlapping side views.",
"Torna en sentit contrari i cobreix l’altre costat.": "Come back the other way and cover the other side.",
"Repeteix zones amb vehicles, persones, vidre o oclusions.": "Repeat areas with vehicles, people, glass or occlusions.",
"Espai exterior": "Outdoor space",
"Divideix l’espai en trams amb punts comuns.": "Split the space into sections with shared points.",
"Fes passades creuades mantenint punts de referència.": "Make crossed passes keeping reference points.",
"Revisa les zones amb poca textura o llum variable.": "Check areas with little texture or variable light.",
"Escena lliure": "Free scene",
"Comença per les vistes generals solapades.": "Start with overlapping wide views.",
"Canvia de perspectiva mantenint zones comunes.": "Change perspective while keeping shared areas.",
"Afegeix vistes complementàries dels buits.": "Add complementary views of the gaps.",
"NÚVOL DE PUNTS": "POINT CLOUD",
"MALLA 3D TEXTURITZADA": "TEXTURED 3D MESH",
"ORTOFOTO GEOTIFF": "GEOTIFF ORTHOPHOTO",
"MDS ELEVACIÓ GEOTIFF": "DSM ELEVATION GEOTIFF",
"Amb GPS EXIF": "With EXIF GPS",
"Borroses / Dup.": "Blurry / Dup.",
"Selecciona totes": "Select all",
"$removed fotos borroses excloses.": "$removed blurry photos excluded.",
"Cap foto borrosa seleccionada.": "No blurry photos selected.",
"Exclou borroses": "Exclude blurry",
"$removed preses duplicades excloses.": "$removed duplicate shots excluded.",
"Cap presa duplicada activa.": "No active duplicate shots.",
"Exclou duplicades": "Exclude duplicates",
"Encara no hi ha cap captura en aquest projecte. Fes fotos/vídeo a «Captura» o importa una carpeta SD de dron.": "There are no captures in this project yet. Take photos/video in “Capture” or import a drone SD folder.",
"Selecciona com a mínim 3 fotografies solapades (o extreu fotogrames d’un vídeo) per reconstruir en 3D.": "Select at least 3 overlapping photos (or extract frames from a video) to reconstruct in 3D.",
"Fotografia": "Photo",
"Fotograma vídeo": "Video frame",
"Borrosa": "Blurry",
"Nítida (${sharp.toInt()})": "Sharp (${sharp.toInt()})",
"Elimina captura": "Delete capture",
"Vídeo capturat / importat": "Captured / imported video",
"Extreu": "Extract",
"Elimina vídeo": "Delete video",
"Extraient fotogrames nítids del vídeo…": "Extracting sharp frames from the video…",
"$count fotogrames extrets i seleccionats per al processament.": "$count frames extracted and selected for processing.",
"Previsualització de la captura": "Capture preview",
"Extreu fotogrames per a 3D / 3DGS": "Extract frames for 3D / 3DGS",
"Tria cada quant de temps extreure fotogrames (0.5 s–1.0 s recomanat per a òrbites ràpides o dron):": "Choose how often to extract frames (0.5 s–1.0 s recommended for fast orbits or drone):",
"Resolució màxima del fotograma:": "Maximum frame resolution:",
"Extreu fotogrames": "Extract frames",
"Enrere": "Back",
"El fitxer supera el límit del visor o és buit.": "The file exceeds the viewer limit or is empty.",
"SPLAT truncat.": "SPLAT truncated.",
"Format Gaussian incompatible.": "Unsupported Gaussian format.",
"El visor admet fins a $MAX_SPLATS splats.": "The viewer supports up to $MAX_SPLATS splats.",
"El fitxer supera el límit de 512 MiB o és buit.": "The file exceeds the 512 MiB limit or is empty.",
"Format d’actiu no compatible: $format": "Unsupported asset format: $format",
"Cal un PLY Gaussian binari little-endian.": "A binary little-endian Gaussian PLY is required.",
"El PLY ha de començar amb l’element vertex.": "The PLY must start with the vertex element.",
"El PLY no conté els atributs Gaussian.": "The PLY doesn't contain the Gaussian attributes.",
"Dades PLY truncades o fora dels límits del visor.": "PLY data truncated or outside the viewer limits.",
"Capçalera PLY invàlida.": "Invalid PLY header.",
"Format PLY no admès.": "Unsupported PLY format.",
"El PLY no conté cap element vertex.": "The PLY doesn't contain a vertex element.",
"El PLY no conté coordenades x/y/z.": "The PLY doesn't contain x/y/z coordinates.",
"Nombre de punts PLY fora dels límits.": "PLY point count out of bounds.",
"Dades PLY binàries truncades.": "Binary PLY data truncated.",
"Propietat PLY incompatible.": "Unsupported PLY property.",
"Fitxer GLB massa curt.": "GLB file too short.",
"GLB truncat.": "GLB truncated.",
"Cal una malla glTF 2.0 binària (.glb).": "A binary glTF 2.0 mesh (.glb) is required.",
"Longitud GLB invàlida o truncada.": "Invalid or truncated GLB length.",
"Fitxer GeoTIFF massa curt.": "GeoTIFF file too short.",
"GeoTIFF truncat.": "GeoTIFF truncated.",
"Capçalera GeoTIFF / TIFF invàlida.": "Invalid GeoTIFF / TIFF header.",
"SPZ truncat.": "SPZ truncated.",
"Cal un SPZ v2 (gzip).": "An SPZ v2 (gzip) file is required.",
"SPZ fora dels límits del visor.": "SPZ outside the viewer limits.",
"Dades SPZ més llargues del que indica la capçalera.": "SPZ data longer than the header indicates.",
"S’ha superat el límit del fitxer.": "The file limit was exceeded.",
"No s’ha trobat el fitxer local de l’actiu a l’emmagatzematge del dispositiu.": "The asset's local file wasn't found in the device storage.",
"El procés gràfic del visor s’ha aturat per límit de memòria. Pots exportar el fitxer o pujar-lo gratuïtament a MosaicEarth MyEarth.": "The viewer's graphics process stopped because of a memory limit. You can export the file or upload it for free to MosaicEarth MyEarth.",
"Actualitza MyEarth": "Update MyEarth",
"Exporta": "Export",
"Comparteix": "Share"
},
"new": {
"Activa el Bluetooth del mòbil.": "Turn on your phone's Bluetooth.",
"Adreça BLE invàlida.": "Invalid BLE address.",
"Aquest dispositiu no té Bluetooth.": "This device doesn't have Bluetooth.",
"Cal permís Bluetooth per connectar el receptor BLE.": "Bluetooth permission is required to connect the BLE receiver.",
"Connexió BLE tancada (status=": "BLE connection closed (status=",
"El dispositiu no exposa cap servei sèrie UART BLE compatible.": "The device doesn't expose a compatible BLE UART serial service.",
"Escaneja i selecciona un receptor GNSS BLE.": "Scan and select a BLE GNSS receiver.",
"No s'ha pogut iniciar la connexió BLE.": "Couldn't start the BLE connection.",
"No s'han pogut descobrir els serveis BLE (": "Couldn't discover the BLE services (",
"Bloqueig enfocament AF": "AF focus lock",
"Connecta el receptor GNSS RTK (toca «RTK Off»)": "Connect the RTK GNSS receiver (tap “RTK Off”)",
"Esperant RTK FIX (": "Waiting for RTK FIX (",
"RTK FIX llest · Prem el botó (cada %.2f m)": "RTK FIX ready · Press the button (every %.2f m)",
"Vídeo": "Video",
"1,5 s": "1.5 s",
" · geo.txt automàtic": " · geo.txt automatic",
") · geo.txt inclòs": ") · geo.txt included",
"S’adjuntaran automàticament les coordenades RTK i sigmes al núvol mitjançant geo.txt (": "RTK coordinates and sigmas will be attached automatically to the cloud job via geo.txt (",
"S’adjuntaran automàticament les coordenades RTK i sigmes al núvol mitjançant geo.txt.": "RTK coordinates and sigmas will be attached automatically to the cloud job via geo.txt.",
"Alçada mm": "Height mm",
"Autoritza escaneig Bluetooth LE": "Allow Bluetooth LE scanning",
"Autoritza permís Bluetooth": "Allow Bluetooth permission",
"Autoritza ubicació precisa": "Allow precise location",
"Desa i tanca": "Save and close",
"Desa perfil": "Save profile",
"Detecta USB-C": "Detect USB-C",
"El meu mòbil": "My phone",
"Exporta ODM (geo.txt)": "Export ODM (geo.txt)",
"IP o Host (NMEA / LLH)": "IP or Host (NMEA / LLH)",
"Latència (ms)": "Latency (ms)",
"Nom nou perfil": "New profile name",
"Només RTK FIX": "RTK FIX only",
"Pas auto (m)": "Auto step (m)",
"Prof. mm": "Depth mm",
"Servidor / Caster": "Server / Caster",
"Configura": "Configure",
"Usuari": "Username",
"Actualitza": "Refresh",
"Bastó topogràfic (350 / 40 mm)": "Survey pole (350 / 40 mm)",
"Sense offset (0, 0, 0)": "No offset (0, 0, 0)",
"Suport superior (135 / 35 mm)": "Top mount (135 / 35 mm)",
"Activa la ubicació (GPS) al sistema Android.": "Turn on location (GPS) in Android settings.",
"Cal permís d'ubicació precisa per llegir Mock Location / GPS extern.": "Precise location permission is required to read Mock Location / external GPS.",
"GPS intern (activa Mock Location a l'app del receptor)": "Internal GPS (enable Mock Location in the receiver's app)",
"Mock Location / Sistema Android": "Mock Location / Android system",
"Mock Location actiu": "Mock Location active",
"Proveïdor d'ubicació desactivat.": "Location provider is disabled.",
"Servei d'ubicació no disponible.": "Location service unavailable.",
" · Reintentant…": " · Retrying…",
"Actiu · /": "Active · /",
"Configura el servidor i mountpoint NTRIP.": "Set the NTRIP server and mountpoint.",
"Connectant NTRIP a ": "Connecting NTRIP to ",
"Error NTRIP": "NTRIP error",
"Introdueix l'adreça del servidor NTRIP.": "Enter the NTRIP server address.",
"NTRIP: el servidor ha retornat Sourcetable (revisa el mountpoint).": "NTRIP: the server returned a Sourcetable (check the mountpoint).",
"NTRIP: mountpoint «": "NTRIP: mountpoint “",
"» no trobat (404).": "” not found (404).",
"NTRIP: usuari o contrasenya incorrectes (401).": "NTRIP: incorrect username or password (401).",
"Connectant…": "Connecting…",
"Desactivat": "Disabled",
"Actiu": "Active",
"No hi ha fotografies seleccionades per exportar.": "No photos selected to export.",
" captures sense RTK FIX excloses.": " captures without RTK FIX excluded.",
" fotos + geo.txt + session_raw.csv).": " photos + geo.txt + session_raw.csv).",
"Dataset ODM exportat (": "ODM dataset exported (",
"Exportant dataset ODM (fotos + geo.txt + CSV)…": "Exporting ODM dataset (photos + geo.txt + CSV)…",
"Totes les actives tenen RTK FIX.": "All active captures have RTK FIX.",
"El·lipsoidal (WGS84/ETRS89)": "Ellipsoidal (WGS84/ETRS89)",
"Ortomètrica (Geoide MSL)": "Orthometric (MSL geoid)",
"Autoritza accés USB a ": "Allow USB access to ",
"Cap mountpoint trobat al Sourcetable.": "No mountpoints found in the Sourcetable.",
"Carregant…": "Loading…",
"Cerca mountpoints": "Find mountpoints",
"Client NTRIP integrat": "Built-in NTRIP client",
"Compatible amb Nordic UART, u-blox SPS, Reach RX i ponts BLE sèrie.": "Compatible with Nordic UART, u-blox SPS, Reach RX and BLE serial bridges.",
"Configura un receptor GNSS RTK": "Set up an RTK GNSS receiver",
"Connecta receptor ara": "Connect receiver now",
"Connecta un receptor GNSS per cable USB-C OTG (CDC-ACM, u-blox ZED-F9P, CP210x, FTDI o CH340).": "Connect a GNSS receiver by USB-C OTG cable (CDC-ACM, u-blox ZED-F9P, CP210x, FTDI or CH340).",
"Connexió": "Connection",
"Correccions diferencials RTCM3 directament al receptor (ideal per plaques u-blox ZED-F9P, LC29H o receptors per USB-C / Bluetooth sense client NTRIP intern).": "RTCM3 differential corrections straight to the receiver (ideal for u-blox ZED-F9P or LC29H boards, or USB-C / Bluetooth receivers without a built-in NTRIP client).",
"Cota vertical i disparador RTK": "Vertical height and RTK trigger",
"Desconnecta receptor": "Disconnect receiver",
"Dispositius Bluetooth aparellats": "Paired Bluetooth devices",
"Elimina perfil": "Delete profile",
"Envia NMEA GGA periòdic (VRS)": "Send periodic NMEA GGA (VRS)",
"Escaneja receptors BLE propers": "Scan for nearby BLE receivers",
"Escanejant BLE… (toca per aturar)": "Scanning BLE… (tap to stop)",
"Estat Fix": "Fix status",
"No hi ha dispositius Bluetooth aparellats. Aparella el receptor GNSS als ajustos Bluetooth d’Android.": "No paired Bluetooth devices. Pair the GNSS receiver in Android's Bluetooth settings.",
"No s'ha pogut carregar el Sourcetable.": "Couldn't load the Sourcetable.",
"Només amb FIX": "Only with FIX",
"Perfil de Lever Arm (antena ↔ lent càmera)": "Lever arm profile (antenna ↔ camera lens)",
"Precisió H / V": "Accuracy H / V",
"Receptor GNSS RTK": "RTK GNSS receiver",
"Receptor GNSS RTK extern": "External RTK GNSS receiver",
"Receptors USB-C OTG": "USB-C OTG receivers",
"Rep la posició RTK i frases NMEA d’apps externes via Mock Location d’Android (Trimble Mobile Manager, Leica Zeno Connect, Emlid Flow, SW Maps…).": "Receives the RTK position and NMEA sentences from external apps through Android Mock Location (Trimble Mobile Manager, Leica Zeno Connect, Emlid Flow, SW Maps…).",
"Tipus de connexió": "Connection type",
"Velocitat sèrie (Baud rate)": "Serial speed (baud rate)",
"Perfil ": "Profile ",
"Seleccionat: ": "Selected: ",
"Error de connexió": "Connection error",
"Desconnectat": "Disconnected",
"Connectat": "Connected",
"Autònom (SINGLE)": "Standalone (SINGLE)",
"Diferencial (DGPS)": "Differential (DGPS)",
"Estimat (DR)": "Estimated (DR)",
"RTK FIX (centimètric)": "RTK FIX (centimeter)",
"Sense fix GNSS": "No GNSS fix",
"Cal permís de Bluetooth per connectar el receptor GNSS.": "Bluetooth permission is required to connect the GNSS receiver.",
"Cap receptor Bluetooth seleccionat o aparellat.": "No Bluetooth receiver selected or paired.",
"Completa servidor i mountpoint NTRIP": "Fill in the NTRIP server and mountpoint",
"Connectant BLE a ": "Connecting BLE to ",
"Connectant a ": "Connecting to ",
"Connectant per Bluetooth a ": "Connecting via Bluetooth to ",
"Connectant per USB-C OTG…": "Connecting via USB-C OTG…",
"Escoltant Mock Location / GPS extern…": "Listening for Mock Location / external GPS…",
"Introdueix IP o host TCP": "Enter TCP IP or host",
"Introdueix la IP o host del receptor TCP.": "Enter the IP or host of the TCP receiver.",
"Perfil personalitzat": "Custom profile",
"Reconnectant al receptor GNSS…": "Reconnecting to the GNSS receiver…",
"receptor BLE": "BLE receiver",
"receptor aparellat": "paired receiver",
"Aquest dispositiu no suporta USB Host OTG.": "This device doesn't support USB Host OTG.",
"Cal autoritzar l'accés USB a «": "USB access must be allowed for “",
"».": "”.",
"Cap receptor GNSS USB-C OTG detectat.": "No USB-C OTG GNSS receiver detected.",
"El dispositiu USB s'ha desconnectat.": "The USB device was disconnected.",
"No s'ha pogut obrir el port USB (": "Couldn't open the USB port (",
"No s'ha pogut reclamar la interfície USB sèrie.": "Couldn't claim the USB serial interface.",
"No s'han trobat endpoints sèrie USB (Bulk IN/OUT).": "No USB serial endpoints found (Bulk IN/OUT).",
"Receptor USB-C desconnectat.": "USB-C receiver disconnected.",
"El visor admet fins a 600000 splats.": "The viewer supports up to 600000 splats.",
"desat": "saved",
"No s'ha pogut actualitzar el paquet XMP de la fotografia.": "Couldn't update the photo's XMP packet."
},
"js": [
[
"L’actiu no es pot renderitzar al visor mòbil. Pots exportar-lo o pujar-lo a MosaicEarth.",
"The asset can't be rendered in the mobile viewer. You can export it or upload it to MosaicEarth."
],
[
"Context WebGL perdut per límit de memòria gràfica.",
"WebGL context lost due to graphics memory limit."
],
[
"Graella",
"Grid"
],
[
"Carregant malla 3D texturitzada (.glb)…",
"Loading textured 3D mesh (.glb)…"
],
[
"No s'ha pogut llegir el fitxer GLB (",
"Couldn't read the GLB file ("
],
[
"Fitxer GLB buit",
"Empty GLB file"
],
[
"Filferro",
"Wireframe"
],
[
"MALLA 3D",
"3D MESH"
],
[
" tris · ${formatCount(vertices)} vèrtexs",
"tris · ${formatCount(vertices)} vertices"
],
[
"Carregant núvol de punts 3D (.ply)…",
"Loading 3D point cloud (.ply)…"
],
[
"No s'ha pogut llegir el núvol PLY (",
"Couldn't read the PLY point cloud ("
],
[
"Núvol PLY buit",
"Empty PLY point cloud"
],
[
"Punts −",
"Points −"
],
[
"Punts +",
"Points +"
],
[
"NÚVOL PLY",
"PLY POINT CLOUD"
],
[
"${formatCount(posAttr.count)} punts",
"${formatCount(posAttr.count)} points"
],
[
"Carregant capa ràster GeoTIFF…",
"Loading GeoTIFF raster layer…"
],
[
"MDS GEOTIFF",
"DSM GEOTIFF"
],
[
"ORTOFOTO GEOTIFF",
"ORTHOPHOTO GEOTIFF"
],
[
"No s'ha pogut llegir el fitxer Gaussian",
"Couldn't read the Gaussian file"
],
[
"Carregant el model 3D Gaussian Splat…",
"Loading the 3D Gaussian Splat model…"
],
[
"Gira eix",
"Rotate axis"
],
[
"L’actiu no s’ha pogut mostrar al visor mòbil${detail}.",
"The asset couldn't be displayed in the mobile viewer${detail}."
]
],
"html": [
[
"<html lang=\"ca\">",
"<html lang=\"en\">"
],
[
"Visor 3D &amp; Geoespacial · MosaicEarth Capture",
"3D &amp; Geospatial Viewer · MosaicEarth Capture"
],
[
"aria-label=\"Visor 3D i Geoespacial\"",
"aria-label=\"3D and Geospatial Viewer\""
],
[
">Centra vista<",
">Center view<"
],
[
"Carregant l’actiu 3D / geoespacial…",
"Loading 3D / geospatial asset…"
]
]
}

CATALAN = re.compile(r"[àèéíòóúïüçÀÈÉÍÒÓÚÏÜÇ]|l·l|’|«|»")
VAR = re.compile(r'\$\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}|\$[A-Za-z_]\w*')

def decode_k(s):
    out, i = [], 0
    while i < len(s):
        c = s[i]
        if c != '\\' or i + 1 >= len(s):
            out.append(c); i += 1; continue
        n = s[i + 1]
        if n == 'u' and re.fullmatch(r'[0-9a-fA-F]{4}', s[i + 2:i + 6] or ''):
            out.append(chr(int(s[i + 2:i + 6], 16))); i += 6; continue
        out.append({'n': '\n', 'r': '\r', 't': '\t', 'b': '\b', '"': '"', "'": "'", '\\': '\\', '$': '$'}.get(n, '\\' + n))
        i += 2
    return ''.join(out)

def encode_k(s):
    o = []
    for i, ch in enumerate(s):
        if ch == '\\': o.append('\\\\')
        elif ch == '"': o.append('\\"')
        elif ch == '\n': o.append('\\n')
        elif ch == '\r': o.append('\\r')
        elif ch == '\t': o.append('\\t')
        elif ch == '$' and i + 1 < len(s) and (s[i + 1] == '{' or s[i + 1].isalpha() or s[i + 1] == '_'): o.append('\\$')
        else: o.append(ch)
    return ''.join(o)

# ---- translation tables -------------------------------------------------------------
RAW = {k: v for k, v in DATA['kt_raw'].items() if '\\"' not in k}        # whole template literals (source form)
M = {}                                                                    # decoded literal -> translation
for k, v in DATA['kt_raw'].items():
    if '\\"' in k: continue
    M[decode_k(k)] = decode_k(v)
M.update(DATA['new'])

PM = {'projecte': 'project', 'projectes': 'projects'}                     # pieces of templates
for s, d in list(M.items()):
    if '$' not in s: continue
    ps, pd = VAR.split(s), VAR.split(d)
    if len(ps) != len(pd): continue
    for a, b in zip(ps, pd):
        if a.strip() and a.strip() != b.strip(): PM[a.strip()] = b.strip()

def translate(L):
    if L in M: return M[L]
    st = L.strip()
    if st and st in PM:
        return L[:len(L) - len(L.lstrip())] + PM[st] + L[len(L.rstrip()):]
    return None

# ---- Kotlin scanner ------------------------------------------------------------------
class Kt:
    def __init__(self):
        self.changed = 0
        self.literals = []          # (decoded text) of every literal in the OUTPUT, for the leftover check

    def chunk(self, raw):
        dec = decode_k(raw)
        tr = translate(dec)
        if tr is None or tr == dec: return raw
        self.changed += 1
        return encode_k(tr)

    def string(self, t, i):
        j, parts, buf = i + 1, [], []
        def flush():
            if buf: parts.append(('lit', ''.join(buf))); buf.clear()
        while True:
            c = t[j]
            if c == '\\': buf.append(t[j:j + 2]); j += 2; continue
            if c == '"': break
            if c == '$' and t[j + 1] == '{':
                flush()
                inner, k = self.code(t, j + 2, True)
                parts.append(('expr', inner)); j = k + 1; continue
            if c == '$' and (t[j + 1].isalpha() or t[j + 1] == '_'):
                flush(); m = re.match(r'\$[A-Za-z_]\w*', t[j:]); parts.append(('var', m.group(0))); j += len(m.group(0)); continue
            buf.append(c); j += 1
        flush()
        raw_whole = t[i + 1:j]
        if any(p[0] != 'lit' for p in parts):
            if raw_whole in RAW:
                self.changed += 1; res = RAW[raw_whole]
            else:
                res = ''.join(self.chunk(p[1]) if p[0] == 'lit' else ('${' + p[1] + '}' if p[0] == 'expr' else p[1]) for p in parts)
        else:
            res = self.chunk(raw_whole)
        self.literals.append(decode_k(re.sub(r'\$\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}', '', res)))
        return '"' + res + '"', j + 1

    def code(self, t, i, stop_at_brace=False):
        out, depth, n = [], 0, len(t)
        while i < n:
            c = t[i]
            if t.startswith('//', i):
                j = t.find('\n', i); j = n if j < 0 else j; out.append(t[i:j]); i = j; continue
            if t.startswith('/*', i):
                j = t.find('*/', i + 2); j = n if j < 0 else j + 2; out.append(t[i:j]); i = j; continue
            if t.startswith('"""', i):
                j = t.find('"""', i + 3); j = n if j < 0 else j + 3
                while j < n and t[j] == '"': j += 1
                out.append(t[i:j]); i = j; continue
            if c == '"':
                s, i = self.string(t, i); out.append(s); continue
            if c == "'":
                j = i + 3 if t[i + 1] != '\\' else t.find("'", i + 3) + 1
                out.append(t[i:j]); i = j; continue
            if stop_at_brace:
                if c == '{': depth += 1
                elif c == '}':
                    if depth == 0: return ''.join(out), i
                    depth -= 1
            out.append(c); i += 1
        return ''.join(out), i

def main():
    strict = '--strict' in sys.argv
    if not os.path.isdir('app/src'):
        sys.exit('Run this from the repository root (the folder that contains app/ and viewer-web/).')
    total = files = 0; leftovers = []
    for p in sorted(glob.glob('app/src/**/*.kt', recursive=True)):
        src = open(p, encoding='utf8').read()
        k = Kt(); new, _ = k.code(src, 0)
        if new != src:
            open(p, 'w', encoding='utf8').write(new); files += 1; total += k.changed
        for lit in k.literals:
            if CATALAN.search(lit): leftovers.append((p, lit))
    print(f'Kotlin: {total} strings translated in {files} files')
    # embedded 3D viewer
    miss = []
    for path, pairs in (('viewer-web/viewer.js', DATA['js']), ('app/src/main/assets/viewer/index.html', DATA['html'])):
        if not os.path.isfile(path): miss.append(path); continue
        t = open(path, encoding='utf8').read(); n = 0
        for s, d in pairs:
            if s in t: t = t.replace(s, d); n += 1
            elif d not in t: miss.append(f'{path}: {s[:50]}')
        open(path, 'w', encoding='utf8').write(t); print(f'{path}: {n} strings translated')
    for p, lit in leftovers: print('WARNING untranslated Catalan text:', p, repr(lit)[:100])
    for m in miss: print('WARNING viewer text not found:', m)
    if strict and (leftovers or miss): sys.exit(1)
    print('OK')

if __name__ == '__main__':
    main()
