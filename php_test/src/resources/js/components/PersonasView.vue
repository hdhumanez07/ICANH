<template>
  <div class="space-y-6 animate-fade-in">
    <div class="bg-zinc-900 rounded-lg border border-zinc-800 p-6">
      <h2 class="text-2xl font-semibold text-zinc-50 mb-6 flex items-center">
        <span class="bg-emerald-600 p-2.5 rounded-lg mr-3">
          <i class="fas fa-users text-white text-lg"></i>
        </span>
        Gestión de Personas
      </h2>

      <!-- Formulario -->
      <div class="bg-zinc-800 rounded-lg p-5 mb-6 border border-zinc-700">
        <h3 class="text-lg font-medium mb-4 text-zinc-100">
          <i class="fas fa-user-plus mr-2"></i>{{ editingId ? 'Editar Persona' : 'Nueva Persona' }}
        </h3>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
          <input v-model="form.nombre" type="text" placeholder="Nombre completo"
            class="px-3 py-2 bg-zinc-900 border border-zinc-700 rounded-md text-zinc-100 placeholder-zinc-500 focus:outline-none focus:ring-2 focus:ring-emerald-500 focus:border-transparent transition-all text-sm">
          <input v-model="form.cedula" type="text" placeholder="Número de cédula"
            class="px-3 py-2 bg-zinc-900 border border-zinc-700 rounded-md text-zinc-100 placeholder-zinc-500 focus:outline-none focus:ring-2 focus:ring-emerald-500 focus:border-transparent transition-all text-sm">
          <div class="flex space-x-2">
            <button @click="savePersona"
              class="flex-1 bg-emerald-600 hover:bg-emerald-700 text-white px-4 py-2 rounded-md transition-all font-medium text-sm shadow-lg shadow-emerald-600/20">
              <i class="fas fa-save mr-2"></i>{{ editingId ? 'Actualizar' : 'Guardar' }}
            </button>
            <button v-if="editingId" @click="resetForm"
              class="bg-zinc-700 hover:bg-zinc-600 text-zinc-200 px-3 py-2 rounded-md transition-all">
              <i class="fas fa-times"></i>
            </button>
          </div>
        </div>
        <div v-if="error" class="mt-3 p-3 bg-red-950/50 border border-red-900 text-red-400 rounded-md text-sm">
          <i class="fas fa-exclamation-triangle mr-2"></i>{{ error }}
        </div>
      </div>

      <!-- Lista -->
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        <div v-for="persona in personas" :key="persona.id"
          class="bg-zinc-800 rounded-lg p-5 border border-zinc-700 hover:border-zinc-600 transition-all duration-200 hover:shadow-lg hover:shadow-emerald-600/10">
          <div class="flex justify-between items-start mb-3">
            <div class="flex-1">
              <h4 class="text-lg font-semibold text-zinc-100 mb-1.5">{{ persona.nombre }}</h4>
              <p class="text-zinc-400 flex items-center text-sm">
                <i class="fas fa-id-card text-emerald-500 mr-2"></i>
                {{ persona.cedula }}
              </p>
            </div>
            <div class="flex space-x-1.5">
              <button @click="editPersona(persona)"
                class="bg-zinc-700 hover:bg-blue-600 text-zinc-300 hover:text-white p-2 rounded-md transition-all">
                <i class="fas fa-edit text-sm"></i>
              </button>
              <button @click="deletePersona(persona.id)"
                class="bg-zinc-700 hover:bg-red-600 text-zinc-300 hover:text-white p-2 rounded-md transition-all">
                <i class="fas fa-trash text-sm"></i>
              </button>
            </div>
          </div>
          <div class="mt-3 pt-3 border-t border-zinc-700">
            <p class="text-sm text-zinc-500 flex items-center">
              <i class="fas fa-car text-zinc-600 mr-2"></i>
              <span class="font-medium text-zinc-400">{{ persona.vehiculos ? persona.vehiculos.length : 0 }}</span>
              <span class="ml-1">vehículos</span>
            </p>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
<script setup>
import { storeToRefs } from 'pinia';
import { usePersonasStore } from '../stores/personas';

const personasStore = usePersonasStore();
const { personas, loading, error, editingId, form } = storeToRefs(personasStore);
const { savePersona, editPersona, deletePersona, resetForm } = personasStore;
</script>

<style scoped>
@keyframes fade-in {
  from {
    opacity: 0;
    transform: translateY(20px);
  }

  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.animate-fade-in {
  animation: fade-in 0.5s ease-out;
}
</style>
