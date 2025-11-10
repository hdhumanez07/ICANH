<template>
  <div class="fixed bottom-6 right-6 space-y-3 z-50">
    <div v-for="notification in notifications" :key="notification.id" :class="[
      'px-5 py-3 rounded-lg shadow-2xl text-white transform transition-all duration-300 flex items-center space-x-3 animate-slide-in border',
      notification.type === 'success'
        ? 'bg-emerald-950 border-emerald-600'
        : 'bg-red-950 border-red-600'
    ]">
      <i :class="[
        'text-xl',
        notification.type === 'success' ? 'fas fa-check-circle text-emerald-500' : 'fas fa-exclamation-circle text-red-500'
      ]"></i>
      <span class="font-medium text-sm">{{ notification.message }}</span>
    </div>
  </div>
</template>

<script setup>
import { storeToRefs } from 'pinia';
import { useNotificationStore } from '../stores/notifications';

const notificationStore = useNotificationStore();
const { notifications } = storeToRefs(notificationStore);
</script>

<style scoped>
@keyframes slide-in {
  from {
    opacity: 0;
    transform: translateX(100px);
  }

  to {
    opacity: 1;
    transform: translateX(0);
  }
}

.animate-slide-in {
  animation: slide-in 0.4s ease-out;
}
</style>
