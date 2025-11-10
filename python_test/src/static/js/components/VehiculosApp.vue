<template>
  <div class="min-h-screen bg-zinc-950">
    <!-- Header -->
    <AppHeader :active-tab="activeTab" @change-tab="activeTab = $event" />
    <main class="container mx-auto px-6 py-10">
      <!-- Tabs -->
      <MarcasView v-show="activeTab === 'marcas'" />
      <PersonasView v-show="activeTab === 'personas'" />
      <VehiculosView v-show="activeTab === 'vehiculos'" />

      <!-- Loading Overlay -->
      <LoadingOverlay :loading="isLoading" />
    </main>

    <!-- Toast Notifications -->
    <NotificationToast />
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue';
import { storeToRefs } from 'pinia';
import AppHeader from './AppHeader.vue';
import MarcasView from './MarcasView.vue';
import PersonasView from './PersonasView.vue';
import VehiculosView from './VehiculosView.vue';
import NotificationToast from './NotificationToast.vue';
import LoadingOverlay from './LoadingOverlay.vue';
import { useMarcasStore } from '../stores/marcas';
import { usePersonasStore } from '../stores/personas';
import { useVehiculosStore } from '../stores/vehiculos';

const activeTab = ref('marcas');

const marcasStore = useMarcasStore();
const personasStore = usePersonasStore();
const vehiculosStore = useVehiculosStore();

const { loading: loadingMarcas } = storeToRefs(marcasStore);
const { loading: loadingPersonas } = storeToRefs(personasStore);
const { loading: loadingVehiculos } = storeToRefs(vehiculosStore);

const isLoading = computed(() => {
  return loadingMarcas.value || loadingPersonas.value || loadingVehiculos.value;
});

onMounted(async () => {
  await Promise.all([
    marcasStore.fetchMarcas(),
    personasStore.fetchPersonas(),
    vehiculosStore.fetchVehiculos()
  ]);
});
</script>

<style scoped>
/* Los estilos globales están en cada componente individual */
</style>
