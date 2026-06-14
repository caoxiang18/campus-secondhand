<template>
  <div class="publish-page">
    <el-page-header content="发布商品" @back="$router.push('/')" />

    <el-card class="publish-card">
      <template #header>
        <span>填写商品信息</span>
      </template>

      <el-form
        ref="formRef"
        :model="form"
        :rules="rules"
        label-width="100px"
      >
        <el-form-item label="商品标题" prop="title">
          <el-input
            v-model="form.title"
            placeholder="请输入商品标题，例如：高等数学教材"
            maxlength="100"
            show-word-limit
          />
        </el-form-item>

        <el-form-item label="商品分类" prop="category_id">
          <el-select
            v-model="form.category_id"
            placeholder="请选择商品分类"
            style="width: 100%"
          >
            <el-option
              v-for="item in categories"
              :key="item.id"
              :label="item.name"
              :value="item.id"
            />
          </el-select>
        </el-form-item>

        <el-form-item label="商品价格" prop="price">
          <el-input-number
            v-model="form.price"
            :min="0.01"
            :precision="2"
            :step="1"
            style="width: 200px"
          />
        </el-form-item>

        <el-form-item label="商品图片">
          <el-upload
            class="upload-box"
            action="#"
            :auto-upload="false"
            :show-file-list="false"
            :on-change="handleFileChange"
            accept=".jpg,.jpeg,.png,.webp"
          >
            <div v-if="previewUrl" class="preview-box">
              <img :src="previewUrl" class="preview-image" />
            </div>

            <div v-else class="upload-placeholder">
              <el-icon class="upload-icon"><Plus /></el-icon>
              <div>点击选择商品图片</div>
              <div class="upload-tip">支持 jpg / jpeg / png / webp，最大 5MB</div>
            </div>
          </el-upload>

          <div v-if="form.image_url" class="image-url">
            已上传：{{ form.image_url }}
          </div>
        </el-form-item>

        <el-form-item label="商品描述" prop="description">
          <el-input
            v-model="form.description"
            type="textarea"
            :rows="5"
            placeholder="请描述商品成色、使用情况、交易说明等"
            maxlength="1000"
            show-word-limit
          />
        </el-form-item>

        <el-form-item>
          <el-button
            type="primary"
            :loading="submitting"
            @click="handleSubmit"
          >
            发布商品
          </el-button>

          <el-button @click="resetForm">
            重置
          </el-button>

          <el-button @click="$router.push('/')">
            返回首页
          </el-button>
        </el-form-item>
      </el-form>

      <el-alert
        title="商品发布后将进入待审核状态，管理员审核通过后才会在首页展示。"
        type="info"
        show-icon
        :closable="false"
      />
    </el-card>
  </div>
</template>

<script setup>
import { onMounted, reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { Plus } from '@element-plus/icons-vue'

import { getCategoryListApi } from '../api/category'
import { createProductApi } from '../api/product'
import { uploadProductImageApi } from '../api/upload'

const router = useRouter()

const formRef = ref(null)
const submitting = ref(false)
const categories = ref([])
const previewUrl = ref('')

const form = reactive({
  title: '',
  description: '',
  price: 1,
  category_id: '',
  image_url: ''
})

const rules = {
  title: [
    { required: true, message: '请输入商品标题', trigger: 'blur' },
    { min: 1, max: 100, message: '标题长度应在 1 到 100 个字符之间', trigger: 'blur' }
  ],
  category_id: [
    { required: true, message: '请选择商品分类', trigger: 'change' }
  ],
  price: [
    { required: true, message: '请输入商品价格', trigger: 'change' }
  ],
  description: [
    { required: true, message: '请输入商品描述', trigger: 'blur' }
  ]
}

const fetchCategories = async () => {
  categories.value = await getCategoryListApi()
}

const getFullImageUrl = imageUrl => {
  if (!imageUrl) return ''
  if (imageUrl.startsWith('http')) return imageUrl
  return 'http://127.0.0.1:8000' + imageUrl
}

const beforeUploadCheck = file => {
  const allowedTypes = ['image/jpeg', 'image/png', 'image/webp']
  const allowedExt = ['jpg', 'jpeg', 'png', 'webp']

  const fileExt = file.name.split('.').pop().toLowerCase()
  const isValidType = allowedTypes.includes(file.type) || allowedExt.includes(fileExt)
  const isLt5M = file.size / 1024 / 1024 < 5

  if (!isValidType) {
    ElMessage.error('只支持 jpg、jpeg、png、webp 格式图片')
    return false
  }

  if (!isLt5M) {
    ElMessage.error('图片大小不能超过 5MB')
    return false
  }

  return true
}

const handleFileChange = async uploadFile => {
  const file = uploadFile.raw

  if (!file) return

  if (!beforeUploadCheck(file)) {
    return
  }

  previewUrl.value = URL.createObjectURL(file)

  const res = await uploadProductImageApi(file)

  form.image_url = res.data.image_url
  previewUrl.value = getFullImageUrl(form.image_url)

  ElMessage.success('图片上传成功')
}

const handleSubmit = async () => {
  await formRef.value.validate()

  submitting.value = true

  try {
    await createProductApi({
      title: form.title,
      description: form.description,
      price: form.price,
      category_id: form.category_id,
      image_url: form.image_url || null
    })

    ElMessage.success('商品发布成功，等待管理员审核')
    router.push('/my/products')
  } finally {
    submitting.value = false
  }
}

const resetForm = () => {
  form.title = ''
  form.description = ''
  form.price = 1
  form.category_id = ''
  form.image_url = ''
  previewUrl.value = ''

  formRef.value?.clearValidate()
}

onMounted(() => {
  fetchCategories()
})
</script>

<style scoped>
.publish-page {
  max-width: 900px;
  margin: 0 auto;
  padding: 24px;
}

.publish-card {
  margin-top: 20px;
}

.upload-box {
  width: 260px;
}

.upload-placeholder {
  width: 260px;
  height: 180px;
  border: 1px dashed #c0c4cc;
  border-radius: 8px;
  color: #909399;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}

.upload-placeholder:hover {
  border-color: #409eff;
  color: #409eff;
}

.upload-icon {
  font-size: 32px;
  margin-bottom: 8px;
}

.upload-tip {
  font-size: 12px;
  margin-top: 6px;
  color: #999;
}

.preview-box {
  width: 260px;
  height: 180px;
  border-radius: 8px;
  overflow: hidden;
  border: 1px solid #ebeef5;
}

.preview-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.image-url {
  margin-top: 8px;
  font-size: 13px;
  color: #67c23a;
}
</style>