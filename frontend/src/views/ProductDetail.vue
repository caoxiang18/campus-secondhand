<template>
  <div class="detail-page">
    <el-page-header content="商品详情" @back="$router.push('/')" />

    <el-card v-if="product" class="detail-card">
      <el-row :gutter="30">
        <el-col :xs="24" :md="10">
          <div class="image-box">
            <el-image
              v-if="product.image_url"
              :src="getImageUrl(product.image_url)"
              fit="cover"
              class="product-image"
            >
              <template #error>
                <div class="image-placeholder">图片加载失败</div>
              </template>
            </el-image>

            <div v-else class="image-placeholder">
              暂无图片
            </div>
          </div>
        </el-col>

        <el-col :xs="24" :md="14">
          <div class="info">
            <h1>{{ product.title }}</h1>

            <div class="price">￥{{ product.price }}</div>

            <el-descriptions :column="1" border>
              <el-descriptions-item label="商品编号">
                {{ product.id }}
              </el-descriptions-item>

              <el-descriptions-item label="商品状态">
                <el-tag type="success" v-if="product.status === 'on_sale'">在售</el-tag>
                <el-tag v-else>{{ product.status }}</el-tag>
              </el-descriptions-item>

              <el-descriptions-item label="分类 ID">
                {{ product.category_id }}
              </el-descriptions-item>

              <el-descriptions-item label="发布者 ID">
                {{ product.user_id }}
              </el-descriptions-item>

              <el-descriptions-item label="发布时间">
                {{ formatTime(product.created_at) }}
              </el-descriptions-item>
            </el-descriptions>

            <div class="description">
              <h3>商品描述</h3>
              <p>{{ product.description || '暂无描述' }}</p>
            </div>

            <div class="actions">
              <el-button
                v-if="userStore.isLogin"
                :type="isFavorite ? 'warning' : 'default'"
                @click="toggleFavorite"
              >
                {{ isFavorite ? '取消收藏' : '收藏商品' }}
              </el-button>

              <el-button
                type="primary"
                :disabled="!canBuy"
                @click="handleCreateOrder"
              >
                立即下单
              </el-button>

              <el-button @click="$router.push('/')">
                返回首页
              </el-button>
            </div>

            <div v-if="userStore.isLogin && product.user_id === userStore.user?.id" class="owner-tip">
              这是你自己发布的商品，不能购买或收藏。
            </div>
          </div>
        </el-col>
      </el-row>
    </el-card>

    <el-card class="message-card">
      <template #header>
        <div class="card-header">
          <span>商品留言</span>
          <span class="count">共 {{ messages.length }} 条</span>
        </div>
      </template>

      <div v-if="userStore.isLogin" class="message-form">
        <el-input
          v-model="messageContent"
          type="textarea"
          :rows="3"
          maxlength="500"
          show-word-limit
          placeholder="请输入留言内容，例如：商品还在吗？可以便宜一点吗？"
        />

        <div class="message-action">
          <el-button type="primary" @click="submitMessage">
            发布留言
          </el-button>
        </div>
      </div>

      <el-alert
        v-else
        title="登录后可以发布留言"
        type="info"
        show-icon
        :closable="false"
        class="login-alert"
      />

      <el-empty v-if="messages.length === 0" description="暂无留言" />

      <div v-else class="message-list">
        <div
          v-for="item in messages"
          :key="item.id"
          class="message-item"
        >
          <div class="message-top">
            <div>
              <strong>{{ item.user?.username || `用户${item.user_id}` }}</strong>
              <span class="time">{{ formatTime(item.created_at) }}</span>
            </div>

            <el-button
              v-if="canDeleteMessage(item)"
              size="small"
              type="danger"
              text
              @click="handleDeleteMessage(item.id)"
            >
              删除
            </el-button>
          </div>

          <div class="message-content">
            {{ item.content }}
          </div>
        </div>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'

import { useUserStore } from '../store/user'
import { getProductDetailApi } from '../api/product'
import {
  addFavoriteApi,
  getFavoriteStatusApi,
  removeFavoriteApi
} from '../api/favorite'
import {
  createMessageApi,
  deleteMessageApi,
  getProductMessagesApi
} from '../api/message'
import { createOrderApi } from '../api/order'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()

const product = ref(null)
const messages = ref([])
const isFavorite = ref(false)
const messageContent = ref('')

const productId = computed(() => Number(route.params.id))

const canBuy = computed(() => {
  if (!userStore.isLogin) return true
  if (!product.value) return false
  return product.value.status === 'on_sale' && product.value.user_id !== userStore.user?.id
})

const getImageUrl = imageUrl => {
  if (!imageUrl) return ''
  if (imageUrl.startsWith('http')) return imageUrl
  return 'http://127.0.0.1:8000' + imageUrl
}

const formatTime = time => {
  if (!time) return ''
  return new Date(time).toLocaleString()
}

const fetchProduct = async () => {
  product.value = await getProductDetailApi(productId.value)
}

const fetchMessages = async () => {
  messages.value = await getProductMessagesApi(productId.value)
}

const fetchFavoriteStatus = async () => {
  if (!userStore.isLogin) return

  const res = await getFavoriteStatusApi(productId.value)
  isFavorite.value = res.is_favorite
}

const toggleFavorite = async () => {
  if (!userStore.isLogin) {
    ElMessage.warning('请先登录')
    router.push('/login')
    return
  }

  if (!product.value) return

  if (product.value.user_id === userStore.user?.id) {
    ElMessage.warning('不能收藏自己发布的商品')
    return
  }

  if (isFavorite.value) {
    await removeFavoriteApi(productId.value)
    isFavorite.value = false
    ElMessage.success('已取消收藏')
  } else {
    await addFavoriteApi({
      product_id: productId.value
    })
    isFavorite.value = true
    ElMessage.success('收藏成功')
  }
}

const submitMessage = async () => {
  if (!userStore.isLogin) {
    ElMessage.warning('请先登录')
    router.push('/login')
    return
  }

  if (!messageContent.value.trim()) {
    ElMessage.warning('请输入留言内容')
    return
  }

  await createMessageApi({
    product_id: productId.value,
    content: messageContent.value.trim()
  })

  ElMessage.success('留言成功')
  messageContent.value = ''
  fetchMessages()
}

const canDeleteMessage = item => {
  if (!userStore.isLogin) return false
  return item.user_id === userStore.user?.id || userStore.isAdmin
}

const handleDeleteMessage = async messageId => {
  await ElMessageBox.confirm(
    '确定要删除这条留言吗？',
    '提示',
    {
      type: 'warning'
    }
  )

  await deleteMessageApi(messageId)
  ElMessage.success('留言已删除')
  fetchMessages()
}

const handleCreateOrder = async () => {
  if (!userStore.isLogin) {
    ElMessage.warning('请先登录')
    router.push('/login')
    return
  }

  if (!product.value) return

  if (product.value.user_id === userStore.user?.id) {
    ElMessage.warning('不能购买自己发布的商品')
    return
  }

  await ElMessageBox.confirm(
    `确认购买「${product.value.title}」吗？`,
    '确认下单',
    {
      type: 'warning'
    }
  )

  const order = await createOrderApi({
    product_id: productId.value
  })

  ElMessage.success('下单成功')
  router.push('/my/orders')
}

onMounted(async () => {
  await fetchProduct()
  await fetchMessages()
  await fetchFavoriteStatus()
})
</script>

<style scoped>
.detail-page {
  max-width: 1100px;
  margin: 0 auto;
  padding: 24px;
}

.detail-card {
  margin-top: 20px;
  margin-bottom: 24px;
}

.image-box {
  width: 100%;
  height: 360px;
  background: #f0f2f5;
  border-radius: 8px;
  overflow: hidden;
}

.product-image {
  width: 100%;
  height: 360px;
  display: block;
}

.image-placeholder {
  width: 100%;
  height: 360px;
  background: #eef0f3;
  color: #999;
  display: flex;
  align-items: center;
  justify-content: center;
}

.info h1 {
  margin: 0 0 16px;
  color: #1f2937;
}

.price {
  font-size: 30px;
  color: #f56c6c;
  font-weight: bold;
  margin-bottom: 20px;
}

.description {
  margin-top: 20px;
  color: #333;
}

.description h3 {
  margin-bottom: 8px;
}

.description p {
  line-height: 1.8;
  color: #555;
}

.actions {
  margin-top: 24px;
  display: flex;
  gap: 10px;
}

.owner-tip {
  margin-top: 16px;
  color: #e6a23c;
  font-size: 14px;
}

.message-card {
  margin-bottom: 30px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.count {
  color: #888;
  font-size: 14px;
}

.message-form {
  margin-bottom: 20px;
}

.message-action {
  text-align: right;
  margin-top: 10px;
}

.login-alert {
  margin-bottom: 20px;
}

.message-list {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.message-item {
  padding: 14px;
  background: #f9fafb;
  border-radius: 8px;
}

.message-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.time {
  margin-left: 10px;
  font-size: 13px;
  color: #888;
}

.message-content {
  margin-top: 8px;
  line-height: 1.7;
  color: #333;
}
</style>