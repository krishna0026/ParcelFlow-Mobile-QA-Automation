import React from 'react';
import {SafeAreaView, StatusBar, Text, View, StyleSheet} from 'react-native';

export default function App() {
  return (
    <SafeAreaView style={styles.page}>
      <StatusBar barStyle="dark-content" />
      <Text style={styles.brand}>ParcelFlow</Text>
      <Text style={styles.heading}>Your parcels, in one place</Text>
      <View style={styles.card}>
        <Text style={styles.cardTitle}>Track a shipment</Text>
        <Text testID="tracking-placeholder" style={styles.body}>
          Enter a tracking code to see the latest delivery status.
        </Text>
      </View>
      <Text style={styles.note}>Portfolio demo application – sample data only</Text>
    </SafeAreaView>
  );
}

const styles = StyleSheet.create({
  page: {flex: 1, padding: 24, backgroundColor: '#F7F8FA'},
  brand: {fontSize: 16, fontWeight: '700', color: '#3157C8'},
  heading: {fontSize: 27, fontWeight: '700', marginTop: 18, color: '#182230'},
  card: {backgroundColor: '#FFFFFF', padding: 20, borderRadius: 14, marginTop: 28},
  cardTitle: {fontSize: 18, fontWeight: '600', color: '#182230'},
  body: {fontSize: 14, marginTop: 12, color: '#667085'},
  note: {marginTop: 24, fontSize: 12, color: '#667085'}
});
