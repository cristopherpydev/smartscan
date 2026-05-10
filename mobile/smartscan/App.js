import React, { useState } from 'react';
import { Text, View, StyleSheet, Button, Alert, TouchableOpacity } from 'react-native';
import { CameraView, useCameraPermissions } from 'expo-camera';

const API_URI = "http://192.168.0.17:5000"; //NEXT UPDATES
export default function App() {
  // permission and state control of scanner
  const [permission, requestPermission] = useCameraPermissions();
  //by default we set the scanned state as false
  const [scanned, setScanned] = useState(false);

  // while permissions are loaded...
  if (!permission) {
    return (
      <View style={styles.container}>
        <Text style={styles.text}>Cargando cámara...</Text>
      </View>
    );
  }

  // if user didn't accept permissions
  if (!permission.granted) {
    return (
      <View style={styles.container}>
        <Text style={[styles.text, { textAlign: 'center', padding: 20 }]}>
          Necesitamos tu permiso para usar la cámara y escanear códigos QR.
        </Text>
        <Button onPress={requestPermission} title="Conceder Permiso" />
      </View>
    );
  }

  // code detecting
  const handleBarcodeScanned = async ({ type, data }) => {
    //updating with API fetch
    setScanned(true);

    //fetch 
   console.log("Prueba");
   const response = await fetch(API_URI);
   const datos = await response.json();
   console.log(datos);

    Alert.alert(
      "Código detectado", 
      `Tipo: ${type}\nContenido: ${data}`,
      [{ text: "OK"}]
    );
  };

  return (
    <View style={styles.container}>
      <CameraView
        style={StyleSheet.absoluteFillObject}
        onBarcodeScanned={scanned ? undefined : handleBarcodeScanned}
        barcodeScannerSettings={{
          barcodeTypes: ["qr"], 
        }}
      />

      {/* once scanned we show up btn*/}
      {scanned && (
        <View style={styles.overlay}>
          <TouchableOpacity 
            style={styles.button} 
            onPress={() => setScanned(false)}
          >
            <Text style={styles.buttonText}>Toca para escanear otro</Text>
          </TouchableOpacity>
        </View>
      )}
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#000',
    justifyContent: 'center',
    alignItems: 'center',
  },
  text: {
    color: '#fff',
    fontSize: 16,
  },
  overlay: {
    position: 'absolute',
    bottom: 60,
    backgroundColor: 'rgba(0,0,0,0.5)',
    padding: 20,
    borderRadius: 20,
  },
  button: {
    backgroundColor: '#0040ff',
    paddingHorizontal: 25,
    paddingVertical: 15,
    borderRadius: 10,
  },
  buttonText: {
    color: '#fff',
    fontWeight: 'bold',
    fontSize: 18,
  },
});