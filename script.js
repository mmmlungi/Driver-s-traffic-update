// App.js
import React from 'react';
import { NavigationContainer } from '@react-navigation/native';
import { createNativeStackNavigator } from '@react-navigation/native-stack';
import HomeScreen from './screens/HomeScreen';
import LoginScreen from './screens/LoginScreen';
import CreatePostScreen from './screens/CreatePostScreen';
import MapScreen from './screens/MapScreen';
import ChatScreen from './screens/ChatScreen';
import { initializeApp } from 'firebase/app';
import { getFirestore } from 'firebase/firestore';
import { getStorage } from 'firebase/storage';
import messaging from '@react-native-firebase/messaging';

const firebaseConfig = {
  apiKey: 'YOUR_API_KEY',
  authDomain: 'your-app.firebaseapp.com',
  projectId: 'your-app-id',
  storageBucket: 'your-app.appspot.com',
  messagingSenderId: 'SENDER_ID',
  appId: 'APP_ID',
};

initializeApp(firebaseConfig);

const Stack = createNativeStackNavigator();

export default function App() {
  return (
    <NavigationContainer>
      <Stack.Navigator initialRouteName="Login">
        <Stack.Screen name="Login" component={LoginScreen} />
        <Stack.Screen name="Home" component={HomeScreen} />
        <Stack.Screen name="CreatePost" component={CreatePostScreen} />
        <Stack.Screen name="Map" component={MapScreen} />
        <Stack.Screen name="Chat" component={ChatScreen} />
      </Stack.Navigator>
    </NavigationContainer>
  );
}

// Deploy to Web (Expo):
// 1. Run: expo install react-native-web react-dom react-native-screens react-native-safe-area-context
// 2. Add "web" entry in app.json platforms array
// 3. Use `expo start --web` to launch

// MapScreen.js (in ./screens/)
import React, { useEffect, useState } from 'react';
import { View, StyleSheet, Dimensions, TextInput, PermissionsAndroid, Platform } from 'react-native';
import MapView, { Marker } from 'react-native-maps';
import Geolocation from '@react-native-community/geolocation';
import { getFirestore, collection, onSnapshot } from 'firebase/firestore';

export default function MapScreen() {
  const [posts, setPosts] = useState([]);
  const [search, setSearch] = useState('');
  const [userLocation, setUserLocation] = useState({ latitude: -26.2041, longitude: 28.0473 });
  const db = getFirestore();

  useEffect(() => {
    const unsub = onSnapshot(collection(db, 'posts'), snapshot => {
      setPosts(snapshot.docs.map(doc => ({ id: doc.id, ...doc.data() })));
    });
    return unsub;
  }, []);

  useEffect(() => {
    const requestPermission = async () => {
      if (Platform.OS === 'android') {
        const granted = await PermissionsAndroid.request(
          PermissionsAndroid.PERMISSIONS.ACCESS_FINE_LOCATION
        );
        if (granted === PermissionsAndroid.RESULTS.GRANTED) {
          Geolocation.getCurrentPosition(
            position => setUserLocation(position.coords),
            error => console.log(error),
            { enableHighAccuracy: true, timeout: 20000, maximumAge: 1000 }
          );
        }
      } else {
        Geolocation.requestAuthorization();
        Geolocation.getCurrentPosition(
          position => setUserLocation(position.coords),
          error => console.log(error),
          { enableHighAccuracy: true, timeout: 20000, maximumAge: 1000 }
        );
      }
    };
    requestPermission();
  }, []);

  const filteredPosts = posts.filter(post =>
    post.area.toLowerCase().includes(search.toLowerCase()) ||
    post.subarea.toLowerCase().includes(search.toLowerCase())
  );

  return (
    <View style={styles.container}>
      <TextInput
        style={styles.search}
        placeholder="Search by area or subarea"
        value={search}
        onChangeText={setSearch}
      />
      <MapView
        style={styles.map}
        region={{
          latitude: userLocation.latitude,
          longitude: userLocation.longitude,
          latitudeDelta: 0.1,
          longitudeDelta: 0.1,
        }}
        showsUserLocation
      >
        {filteredPosts.map(post => (
          <Marker
            key={post.id}
            coordinate={{ latitude: post.latitude, longitude: post.longitude }}
            title={post.type}
            description={`${post.area} - ${post.subarea}`}
          />
        ))}
      </MapView>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
  },
  search: {
    position: 'absolute',
    top: 10,
    left: 10,
    right: 10,
    zIndex: 1,
    backgroundColor: '#fff',
    padding: 10,
    borderRadius: 8,
  },
  map: {
    width: Dimensions.get('window').width,
    height: Dimensions.get('window').height,
  },
});

