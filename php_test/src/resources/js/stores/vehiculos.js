import { defineStore } from 'pinia';
import { ref } from 'vue';
import axios from 'axios';
import { useNotificationStore } from './notifications';

export const useVehiculosStore = defineStore('vehiculos', () => {
  const vehiculos = ref([]);
  const loading = ref(false);
  const error = ref('');
  const editingId = ref(null);
  const form = ref({ modelo: '', marca_id: '', numero_puertas: '', color: '' });
  const selectedPropietario = ref({});

  const notificationStore = useNotificationStore();

  const loadVehiculos = async () => {
    try {
      const response = await axios.get('/api/vehiculos');
      vehiculos.value = response.data.data;
    } catch (err) {
      notificationStore.show('Error al cargar vehículos', 'error');
    }
  };

  const saveVehiculo = async () => {
    error.value = '';
    loading.value = true;
    try {
      if (editingId.value) {
        await axios.put(`/api/vehiculos/${editingId.value}`, form.value);
        notificationStore.show('Vehículo actualizado exitosamente', 'success');
      } else {
        await axios.post('/api/vehiculos', form.value);
        notificationStore.show('Vehículo creado exitosamente', 'success');
      }
      resetForm();
      await loadVehiculos();
    } catch (err) {
      error.value = err.response?.data?.message || 'Error al guardar vehículo';
      notificationStore.show(error.value, 'error');
    } finally {
      loading.value = false;
    }
  };

  const editVehiculo = (vehiculo) => {
    form.value = {
      modelo: vehiculo.modelo,
      marca_id: vehiculo.marca_id,
      numero_puertas: vehiculo.numero_puertas,
      color: vehiculo.color
    };
    editingId.value = vehiculo.id;
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const deleteVehiculo = async (id) => {
    if (!confirm('¿Está seguro de eliminar este vehículo?')) return;
    loading.value = true;
    try {
      await axios.delete(`/api/vehiculos/${id}`);
      notificationStore.show('Vehículo eliminado exitosamente', 'success');
      await loadVehiculos();
    } catch (err) {
      notificationStore.show('Error al eliminar vehículo', 'error');
    } finally {
      loading.value = false;
    }
  };

  const addPropietario = async (vehiculoId, personaId) => {
    if (!personaId) return;

    loading.value = true;
    try {
      await axios.post(`/api/vehiculos/${vehiculoId}/propietarios`, { persona_id: personaId });
      notificationStore.show('Propietario agregado exitosamente', 'success');
      selectedPropietario.value[vehiculoId] = '';
      await loadVehiculos();
    } catch (err) {
      notificationStore.show(err.response?.data?.message || 'Error al agregar propietario', 'error');
    } finally {
      loading.value = false;
    }
  };

  const removePropietario = async (vehiculoId, personaId) => {
    if (!confirm('¿Remover este propietario del vehículo?')) return;
    loading.value = true;
    try {
      await axios.delete(`/api/vehiculos/${vehiculoId}/propietarios/${personaId}`);
      notificationStore.show('Propietario removido exitosamente', 'success');
      await loadVehiculos();
    } catch (err) {
      notificationStore.show('Error al remover propietario', 'error');
    } finally {
      loading.value = false;
    }
  };

  const resetForm = () => {
    form.value = { modelo: '', marca_id: '', numero_puertas: '', color: '' };
    editingId.value = null;
    error.value = '';
  };

  return {
    vehiculos,
    loading,
    error,
    editingId,
    form,
    selectedPropietario,
    loadVehiculos,
    saveVehiculo,
    editVehiculo,
    deleteVehiculo,
    addPropietario,
    removePropietario,
    resetForm
  };
});
