import { defineStore } from 'pinia'
import { loginApi, getCurrentUserApi } from '../api/auth'

export const useUserStore = defineStore('user', {
  state: () => ({
    token: localStorage.getItem('token') || '',
    user: JSON.parse(localStorage.getItem('user') || 'null')
  }),

  getters: {
    isLogin: state => !!state.token,
    isAdmin: state => state.user?.role === 'admin'
  },

  actions: {
    async login(loginForm) {
      const res = await loginApi(loginForm)

      this.token = res.access_token
      this.user = res.user

      localStorage.setItem('token', res.access_token)
      localStorage.setItem('user', JSON.stringify(res.user))

      return res
    },

    async fetchUser() {
      const res = await getCurrentUserApi()

      this.user = res
      localStorage.setItem('user', JSON.stringify(res))

      return res
    },

    logout() {
      this.token = ''
      this.user = null

      localStorage.removeItem('token')
      localStorage.removeItem('user')
    }
  }
})